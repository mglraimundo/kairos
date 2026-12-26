"""Read zero-based, end-exclusive frame ranges for both offline validators."""
import csv
from fractions import Fraction
from pathlib import Path
from typing import NamedTuple


class Cut(NamedTuple):
    source: Path
    start: int
    end: int
    percent: Fraction
    duration: int


def read_cuts(path):
    cuts = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"source", "in_frame", "out_frame", "speed_percent"} <= set(reader.fieldnames or []):
            raise ValueError("Expected columns source,in_frame,out_frame,speed_percent")
        for row in reader:
            try:
                source = (path.parent / row["source"]).resolve(strict=True)
                start, end = int(row["in_frame"]), int(row["out_frame"])
                percent = Fraction(row["speed_percent"])
                if not source.is_file() or not 0 <= start < end or percent <= 0:
                    raise ValueError("Invalid file, range or speed")
                duration = (end - start) * 100 / percent
                if duration.denominator != 1:
                    raise ValueError("Choose a source range yielding whole timeline frames")
                cuts.append(Cut(source, start, end, percent, int(duration)))
            except (OSError, ValueError, TypeError, ZeroDivisionError) as exc:
                raise ValueError(f"CSV line {reader.line_num}: {exc}") from exc
    if not cuts:
        raise ValueError("Empty cut list")
    return cuts
