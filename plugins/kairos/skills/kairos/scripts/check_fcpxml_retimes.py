"""Check constant-speed Resolve picture cuts and centered dissolves against independent source cuts."""
import argparse
import csv
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path
from urllib.parse import unquote, urlsplit

from cut_list import read_cuts


def seconds(element, key, default=None):
    value = element.get(key, default)
    if not value or not value.endswith("s"):
        raise ValueError(f"Missing or invalid {element.tag} {key}")
    return Fraction(value[:-1])


def check_start(root):
    sequences = root.findall(".//project/sequence")
    if not sequences:
        raise ValueError("No project sequence found")
    for seq in sequences:
        if seconds(seq, "tcStart") != 0:
            raise ValueError('Project sequence must start at 00:00:00:00 (tcStart="0s")')
    return sequences


def check(path, cuts):
    root = ET.parse(path).getroot()
    seq, = check_start(root)
    formats = {f.attrib["id"]: seconds(f, "frameDuration") for f in root.findall("resources/format")}
    assets = {a.attrib["id"]: a for a in root.findall("resources/asset")}
    dt = formats[seq.attrib["format"]]
    spine = seq.find("spine")
    if dt <= 0 or not cuts or spine is None or len(spine.findall("asset-clip")) != len(cuts):
        raise ValueError("Check sequence frame rate and number of cuts")
    cursor = Fraction(0)
    retimed = 0
    # A centered dissolve borrows handles without advancing the edit cursor.
    handles = [[Fraction(0), Fraction(0)] for _ in cuts]
    picture = []
    position = Fraction(0)
    for item in spine:
        j = len(picture)
        if item.tag == "transition":
            half = seconds(item, "duration") / 2
            if (not 0 < j < len(cuts) or handles[j][0] or half <= 0
                    or (half / dt).denominator != 1 or seconds(item, "offset") != position - half):
                raise ValueError(f"Expected one frame-aligned, centered transition after clip {j}")
            handles[j-1][1] = handles[j][0] = half
        elif item.tag == "asset-clip":
            picture.append(item)
            position += cuts[j].duration * dt
        else:
            raise ValueError(f"Unsupported primary storyline item: {item.tag}")
    for i, (clip, cut) in enumerate(zip(picture, cuts), 1):
        asset = assets[clip.attrib["ref"]]
        url = urlsplit(asset.find("media-rep[@kind='original-media']").attrib["src"])
        if url.scheme != "file" or Path(unquote(url.path)).resolve() != cut.source:
            raise ValueError(f"Clip {i}: source differs from cut list")
        if formats[asset.attrib["format"]] != dt or seconds(asset, "start", "0s") != 0:
            raise ValueError(f"Clip {i}: checker requires matching rates and zero-based media")
        length = seconds(asset, "duration")
        duration = seconds(clip, "duration")
        start = seconds(clip, "start", "0s")
        if seconds(clip, "offset", "0s") != cursor or duration != cut.duration * dt:
            raise ValueError(f"Clip {i}: record position or duration differs from cut list")
        maps = clip.findall("timeMap")
        speed = Fraction(1)
        if maps:
            retimed += 1
            points = maps[0].findall("timept")
            if (len(maps) != 1 or len(points) != 2 or maps[0].get("frameSampling", "floor") != "floor"
                    or any(p.get("interp") != "linear" for p in points)):
                raise ValueError(f"Clip {i}: expected a single linear two-point map with floor sampling")
            p, q = points
            if (seconds(p, "time") != 0 or seconds(p, "value") != 0
                    or seconds(q, "value") != length or seconds(q, "time") <= 0):
                raise ValueError(f"Clip {i}: speed map must start at zero and span the full asset")
            speed = length / seconds(q, "time")
        if speed != cut.percent / 100:
            raise ValueError(f"Clip {i}: speed differs from cut list")
        # For a linear map the two endpoints and slope determine every sample.
        first, end = start * speed, (start + duration) * speed
        if not (0 <= first == cut.start * dt < end == cut.end * dt <= length):
            raise ValueError(f"Clip {i}: mapped source range {first/dt}..{end/dt} differs from intended "
                             f"{cut.start}..{cut.end} or is outside the recording")
        before, after = handles[i-1]
        if before + after > duration or first < before * speed or end + after * speed > length:
            raise ValueError(f"Clip {i}: overlapping transitions or insufficient source handles")
        cursor += duration
    if cursor != seconds(seq, "duration"):
        raise ValueError("Sequence duration differs from cut list")
    return len(cuts), retimed, int(cursor / dt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("cuts", type=Path, nargs="?")
    mode.add_argument("--start-only", action="store_true", help="Only check project start timecodes")
    args = parser.parse_args()
    try:
        if args.start_only:
            check_start(ET.parse(args.timeline).getroot())
            print("Project start timecode OK: 00:00:00:00")
        else:
            total, changed, frames = check(args.timeline, read_cuts(args.cuts))
            print(f"Offline timing OK: {total} clips, {changed} speed maps, {frames} frames")
    except (OSError, csv.Error, ValueError, KeyError, AttributeError, ET.ParseError, ZeroDivisionError) as error:
        parser.error(str(error))
