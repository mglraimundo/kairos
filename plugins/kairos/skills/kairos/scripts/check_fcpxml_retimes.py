"""Check flat, constant-speed Resolve FCPXML against independent source cuts."""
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


def check(path, cuts):
    root = ET.parse(path).getroot()
    seq, = root.findall(".//project/sequence")
    formats = {f.attrib["id"]: seconds(f, "frameDuration") for f in root.findall("resources/format")}
    assets = {a.attrib["id"]: a for a in root.findall("resources/asset")}
    dt = formats[seq.attrib["format"]]
    spine = seq.find("spine")
    if dt <= 0 or not cuts or spine is None or len(spine) != len(cuts):
        raise ValueError("Check sequence frame rate and number of cuts")
    origin = seconds(seq, "tcStart", "0s")
    cursor = origin
    retimed = 0
    for i, (clip, cut) in enumerate(zip(spine, cuts), 1):
        if clip.tag != "asset-clip":
            raise ValueError(f"Clip {i}: expected a flat asset-clip spine")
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
        cursor += duration
    if cursor - origin != seconds(seq, "duration"):
        raise ValueError("Sequence duration differs from cut list")
    return len(cuts), retimed, int((cursor - origin) / dt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("cuts", type=Path)
    args = parser.parse_args()
    try:
        total, changed, frames = check(args.timeline, read_cuts(args.cuts))
    except (OSError, csv.Error, ValueError, KeyError, AttributeError, ET.ParseError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(f"Offline timing OK: {total} clips, {changed} speed maps, {frames} frames")
