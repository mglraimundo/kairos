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


def check(folder, *, thumbnail=True):
    files = [p for p in folder.iterdir() if p.name != ".DS_Store"]
    suffixes = {".fcpxml", ".wav", ".srt", ".mp4", ".md"}
    if thumbnail:
        suffixes.add(".png")
    if (len(files) != len(suffixes) or {p.suffix for p in files} != suffixes or len({p.stem for p in files}) != 1
            or any(not p.is_file() or not p.stat().st_size for p in files)):
        raise ValueError("Expected nonempty files with a common stem and extensions " + ", ".join(sorted(suffixes)))
    paths = {p.suffix: p for p in files}
    listing = paths[".md"].read_text(encoding="utf-8-sig").strip()
    if not re.match(r"^# [^\n]+\n\n\S", listing) or len(re.findall(r"^# ", listing, re.M)) != 1:
        raise ValueError("Expected one Markdown H1 followed by a blank line and description")

    root = ET.parse(paths[".fcpxml"]).getroot()
    seq, = check_start(root)
    if thumbnail:
        formats = {f.get("id"): f for f in root.findall("resources/format")}
        check_thumbnail(paths[".png"], formats.get(seq.get("format")))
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
    return len(cues), duration


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--no-thumbnail", action="store_true", help="Check a legacy or opted-out five-file package")
    args = parser.parse_args()
    try:
        count, length = check(args.folder, thumbnail=not args.no_thumbnail)
    except (OSError, ValueError, KeyError, AttributeError, ET.ParseError, ZeroDivisionError,
            EOFError, wave.Error) as error:
        parser.error(str(error))
    files = 5 if args.no_thumbnail else 6
    print(f"Package structure OK: {files} files, {count} subtitles, {float(length):.3f}s. Inspect media separately.")
