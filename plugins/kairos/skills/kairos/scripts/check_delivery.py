"""Check the Kairos package offline. Inspect the render and screenshot separately."""
import argparse
from fractions import Fraction
from pathlib import Path
import re
import struct
import zlib
from urllib.parse import unquote, urlsplit
import wave
import xml.etree.ElementTree as ET

from check_fcpxml_retimes import check_start, seconds


def timestamp(text):
    if not re.fullmatch(r"\d{2}:[0-5]\d:[0-5]\d,\d{3}", text):
        raise ValueError(f"Invalid SRT time {text!r}")
    h, m, s, ms = map(int, re.split("[:,]", text))
    return 3600*h + 60*m + s + Fraction(ms, 1000)


def subtitles(path, duration):
    end = Fraction(0)
    cues = []
    for i, block in enumerate(re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip()), 1):
        number, timing, *lines = block.splitlines()
        start, stop = map(timestamp, timing.split(" --> "))
        if (number != str(i) or not 1 <= len(lines) <= 2 or not end <= start < stop <= duration
                or not any(line.strip() for line in lines)):
            raise ValueError(f"Bad subtitle number, text or timing at cue {i}")
        cues.append((start, stop, "\n".join(lines)))
        end = stop
    goodbye = "Thank you for watching!"
    a, b, text = cues[-1]
    if (text != goodbye or sum(t.count(goodbye) for _, _, t in cues) != 1
            or abs(a - duration + 5) > Fraction(1, 1000) or b - a != 2):
        raise ValueError("Check closing subtitle text and final three-second gap")
    return cues


def check_thumbnail(path, fmt):
    """Check PNG structure and canvas. Frame selection requires visual review."""
    with path.open("rb") as image:
        if image.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("Expected a PNG thumbnail")
        size = None
        has_pixels = False
        while True:
            header = image.read(8)
            if len(header) != 8:
                raise ValueError("Truncated PNG thumbnail")
            length, kind = struct.unpack(">I4s", header)
            if length > path.stat().st_size - image.tell() - 4:
                raise ValueError("Invalid PNG chunk length")
            data = image.read(length)
            if image.read(4) != struct.pack(">I", zlib.crc32(data, zlib.crc32(kind))):
                raise ValueError("Corrupt PNG chunk")
            if size is None:
                if kind != b"IHDR" or length != 13:
                    raise ValueError("Missing PNG header")
                size = struct.unpack(">II", data[:8])
                if not all(size) or (fmt is not None and fmt.get("width") and fmt.get("height")
                                     and size != (int(fmt.get("width")), int(fmt.get("height")))):
                    raise ValueError("Check thumbnail dimensions against the timeline")
            elif kind == b"IDAT" and length:
                has_pixels = True
            elif kind == b"IEND":
                if length or not has_pixels or image.read(1):
                    raise ValueError("Invalid PNG ending or missing image data")
                return


def package_paths(folder, *, thumbnail=True, reel=True):
    """Match exact filenames so another MP4 cannot displace the main video."""
    files = {p for p in folder.iterdir() if p.name != ".DS_Store"}
    timelines = [p for p in files if p.suffix == ".fcpxml"]
    if len(timelines) != 1:
        raise ValueError("Expected one .fcpxml timeline")
    timeline = timelines[0]
    paths = {ext: timeline.with_suffix(ext) for ext in (".fcpxml", ".wav", ".srt", ".mp4", ".md")}
    if thumbnail:
        paths[".png"] = timeline.with_suffix(".png")
    if reel:
        paths["reel"] = folder / (timeline.stem + "_Reel.mp4")
    for path in paths.values():
        if path not in files or not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing or empty file: {path.name}")
    extras = files - set(paths.values())
    if extras:
        raise ValueError("Unexpected files: " + ", ".join(sorted(p.name for p in extras)))
    return paths


def check_reel_opening(frame):
    """Catch a black leader. Inspect gradual fades and composition visually."""
    gray = frame.reformat(width=90, height=160, format="gray")
    plane = gray.planes[0]
    pixels = memoryview(plane)
    for row in range(gray.height):
        start = row * plane.line_size
        if max(pixels[start:start + gray.width]) > 12:
            return
    raise ValueError("Reel starts on black. Open at full brightness without a picture fade-in.")


def check_video(path, size, duration=None, cadence=None, *, reel=False):
    """Decode the standard scored exports. A Reel has its own duration."""
    try:
        import av
    except ImportError as exc:
        raise ValueError("--verify-video requires PyAV. Run with uv run --with av") from exc
    with av.open(str(path)) as media:
        if len(media.streams) != 2 or len(media.streams.video) != 1 or len(media.streams.audio) != 1:
            raise ValueError(f"{path.name}: expected one video and one audio stream")
        video, audio = media.streams.video[0], media.streams.audio[0]
        codec = video.codec_context
        if (codec.width, codec.height) != size or codec.name != "h264":
            raise ValueError(f"{path.name}: expected H.264 at {size[0]} x {size[1]}")
        sound = audio.codec_context
        if sound.name != "aac" or sound.sample_rate != 48000 or sound.channels != 2:
            raise ValueError(f"{path.name}: expected 48 kHz stereo AAC")
        fps = video.average_rate
        if not fps or fps <= 0 or (cadence and fps != cadence):
            raise ValueError(f"{path.name}: check frame rate")
        frames = samples = 0
        codec.thread_count = 4
        for frame in media.decode(video=0, audio=0):
            if isinstance(frame, av.VideoFrame):
                if (frame.pts is None or abs(frame.pts * frame.time_base - frames / fps) > frame.time_base
                        or frame.interlaced_frame):
                    raise ValueError(f"{path.name}: check video timing at frame {frames}")
                if reel and frames == 0:
                    check_reel_opening(frame)
                frames += 1
            else:
                if frame.pts is None or abs(frame.pts * frame.time_base - Fraction(samples, 48000)) > frame.time_base:
                    raise ValueError(f"{path.name}: check audio timing at sample {samples}")
                samples += frame.samples
        length = frames / fps
        # The last decoded AAC block may include encoder padding.
        if not frames or not samples or abs(Fraction(samples, 48000) - length) > Fraction(1024, 48000):
            raise ValueError(f"{path.name}: check decoded audio and video lengths")
        if duration is not None and abs(length - duration) > Fraction(1, 2) / fps:
            raise ValueError(f"{path.name}: video differs from timeline duration")
        print(f"{path.name}: {frames} frames, {float(length):.3f}s")


def check(folder, *, thumbnail=True, reel=True, verify_video=False):
    paths = package_paths(folder, thumbnail=thumbnail, reel=reel)
    listing = paths[".md"].read_text(encoding="utf-8-sig").strip()
    if not re.match(r"^# [^\n]+\n\n\S", listing) or len(re.findall(r"^# ", listing, re.M)) != 1:
        raise ValueError("Expected one Markdown H1 followed by a blank line and description")

    root = ET.parse(paths[".fcpxml"]).getroot()
    seq, = check_start(root)
    formats = {f.get("id"): f for f in root.findall("resources/format")}
    fmt = formats.get(seq.get("format"))
    if thumbnail:
        check_thumbnail(paths[".png"], fmt)
    duration = seconds(seq, "duration")
    cues = subtitles(paths[".srt"], duration)
    with wave.open(str(paths[".wav"])) as audio:
        if (audio.getnchannels() != 2 or audio.getframerate() != 48000
                or abs(audio.getnframes() - 48000 * duration) > 1):
            raise ValueError("Expected full-length stereo 48 kHz PCM WAV")

    music = []
    for asset in root.findall("resources/asset"):
        url = urlsplit(asset.find("media-rep[@kind='original-media']").attrib["src"])
        path = Path(unquote(url.path)).resolve()
        if path == paths[".wav"].resolve():
            music.append(asset.attrib["id"])
        elif url.scheme != "file" or not path.is_file() or path.parent == folder.resolve():
            raise ValueError(f"Check linked original media: {path}")
    if len(music) != 1:
        raise ValueError("Link the delivered WAV exactly once in resources")
    tracks = [c for c in seq.iter("asset-clip") if c.get("ref") == music[0]]
    if (len(tracks) != 1 or seconds(tracks[0], "duration") != duration
            or seconds(tracks[0], "start", "0s") != 0
            or tracks[0].find("adjust-volume[@amount='-10dB']") is None):
        raise ValueError("Expected one full-length music clip at -10dB")
    track = tracks[0]
    parent = next(e for e in seq.iter() if track in e)
    offset = seconds(track, "offset", "0s")
    if parent.tag == "asset-clip":
        offset += seconds(parent, "offset", "0s") - seconds(parent, "start", "0s")
    if offset != 0:
        raise ValueError("Music must start at timeline zero")
    if verify_video:
        if fmt is None or seconds(fmt, "frameDuration") <= 0:
            raise ValueError("Missing or invalid timeline format")
        fps = 1 / seconds(fmt, "frameDuration")
        check_video(paths[".mp4"], (int(fmt.attrib["width"]), int(fmt.attrib["height"])), duration, fps)
        if reel:
            check_video(paths["reel"], (1080, 1920), cadence=fps, reel=True)
    return len(cues), duration


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--no-thumbnail", action="store_true", help="Allow a package without a PNG")
    parser.add_argument("--no-reel", action="store_true", help="Check a legacy package or explicit Reel opt-out")
    parser.add_argument("--verify-video", action="store_true", help="Decode standard MP4s using PyAV")
    args = parser.parse_args()
    try:
        count, length = check(args.folder, thumbnail=not args.no_thumbnail,
                              reel=not args.no_reel, verify_video=args.verify_video)
    except (OSError, ValueError, KeyError, AttributeError, ET.ParseError, ZeroDivisionError,
            EOFError, wave.Error) as error:
        parser.error(str(error))
    files = 5 + int(not args.no_thumbnail) + int(not args.no_reel)
    print(f"Package structure OK: {files} files, {count} subtitles, {float(length):.3f}s. Inspect media separately.")
