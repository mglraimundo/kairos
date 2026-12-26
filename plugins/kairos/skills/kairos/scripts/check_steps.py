"""Locate manually marked operative moments in a same-rate, floor-sampled cut list."""
import argparse
import csv
from math import ceil, floor
from pathlib import Path

from cut_list import read_cuts


def first_sample(cuts, source, start, end):
    """Return (zero-based record frame, source frame), or None if no sample survives."""
    cursor = 0
    for cut in cuts:
        if source == cut.source and start < cut.end and end > cut.start:
            speed = cut.percent / 100
            # First integer local frame for which floor(local * speed) >= start - cut.start.
            local = max(0, ceil((start - cut.start) / speed))
            frame = cut.start + floor(local * speed)
            if local < cut.duration and frame < end:
                return cursor + local, frame
        cursor += cut.duration
    return None


def audit(cuts, path):
    total = missed = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if not {"source", "in_frame", "out_frame", "step"} <= set(rows.fieldnames or []):
            raise ValueError("Expected columns source,in_frame,out_frame,step")
        for row in rows:
            try:
                source = (path.parent / row["source"]).resolve(strict=True)
                start, end = int(row["in_frame"]), int(row["out_frame"])
                step = (row["step"] or "").strip()
                if not source.is_file() or not 0 <= start < end or not step or None in row:
                    raise ValueError("Check file, frame range, step and CSV quoting")
            except (OSError, ValueError, TypeError) as error:
                raise ValueError(f"Steps line {rows.line_num}: {error}") from error
            total += 1
            hit = first_sample(cuts, source, start, end)
            if hit is None:
                missed += 1
                print(f"MISSED  {step}  {source.name} [{start},{end})")
            else:
                print(f"REVIEW  timeline {hit[0]}  {step}  {source.name} frame {hit[1]}")
    if not total:
        raise ValueError("Empty step list")
    print(f"{total - missed}/{total} marked intervals sampled. Review motion at edited speed.")
    return missed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cuts", type=Path)
    parser.add_argument("steps", type=Path)
    args = parser.parse_args()
    try:
        missing = audit(read_cuts(args.cuts), args.steps)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    raise SystemExit(1 if missing else 0)
