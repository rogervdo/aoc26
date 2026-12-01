#!/usr/bin/env python3
"""Fast runner for day scripts in days/.

Usage:
    python main.py                  # run all days, both parts
    python main.py --day 2          # run a single day, both parts
    python main.py --day 2 --part 1 # run only part 1 of day 2
    python main.py --day 2,3 --part 2
    python main.py --day 2 --test   # use days/2_test.txt

Day scripts are any .py files in days/ that define `part1(data)` and/or
`part2(data)`. The matching .txt file (days/2.py -> days/2.txt) is passed
as the `data` argument.
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
import time
from pathlib import Path
from types import ModuleType
from typing import Callable

DAYS_DIR = Path(__file__).parent / "days"
PARTS: tuple[str, ...] = ("part1", "part2")


def format_time(seconds: float) -> str:
    """Human-readable duration: <1 ms in µs, <1 s in ms, else seconds."""
    if seconds < 1e-3:
        return f"{seconds * 1e6:.0f}µs"
    if seconds < 1:
        return f"{seconds * 1e3:.2f}ms"
    return f"{seconds:.3f}s"


def day_input(path: Path, test: bool = False) -> str:
    """Contents of days/<stem>.txt, or days/<stem>_test.txt with --test, "" if missing."""
    txt = path.with_name(f"{path.stem}_test.txt") if test else path.with_suffix(".txt")
    try:
        return txt.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"warn: no input file {txt.name}, passing empty string", file=sys.stderr)
        return ""


def load_day(path: Path) -> ModuleType | None:
    """Import a day module, or None if it fails."""
    name = f"days_{path.stem}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        return None
    module: ModuleType = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # allow relative imports / recursion inside scripts
    spec.loader.exec_module(module)
    return module


def day_modules(day: str | None) -> list[Path]:
    """Resolve the requested day(s) to script paths, sorted numerically."""
    if not DAYS_DIR.is_dir():
        return []
    if day is None or day == "all":
        return sorted(
            (p for p in DAYS_DIR.glob("*.py") if p.stem != "__init__"),
            key=lambda p: (int(p.stem) if p.stem.isdigit() else 10**9, p.stem),
        )
    out: list[Path] = []
    for token in day.split(","):
        token = token.strip()
        matches = sorted(
            (p for p in DAYS_DIR.glob("*.py") if p.stem in (token, token.zfill(2))),
            key=lambda p: p.stem,
        )
        if not matches:
            print(f"error: no script for day '{token}' in {DAYS_DIR}", file=sys.stderr)
            sys.exit(1)
        out.extend(matches)
    return out


def run_part(fn: Callable[[str], object], label: str, data: str) -> float:
    """Run one part, print its output and return the elapsed seconds."""
    start = time.perf_counter()
    result = fn(data)
    elapsed = time.perf_counter() - start
    if result is not None:
        print(f"  {label}: {result}")
    print(f"  {label} time: {format_time(elapsed)}")
    return elapsed


def main() -> None:
    parser = argparse.ArgumentParser(description="Run day scripts from days/")
    parser.add_argument(
        "--day",
        default="all",
        help="day number(s) to run: 2 | 3 | 2,3 | all (default: all)",
    )
    parser.add_argument(
        "--part",
        default="all",
        help="which part(s) to run: 1 | 2 | all (default: all)",
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="use the test input (days/<stem>_test.txt) instead of days/<stem>.txt",
    )
    args = parser.parse_args()

    if args.part not in {"1", "2", "all"}:
        print("error: --part must be 1, 2 or all", file=sys.stderr)
        sys.exit(1)

    day = None if args.day == "all" else args.day
    wanted = {"part1", "part2"} if args.part == "all" else {f"part{args.part}"}

    paths = day_modules(day)
    if not paths:
        print(f"error: no day scripts found in {DAYS_DIR}", file=sys.stderr)
        sys.exit(1)

    failures = 0
    total = 0.0
    for path in paths:
        module = load_day(path)
        if module is None:
            print(f"error: {path} could not be imported", file=sys.stderr)
            failures += 1
            continue
        fns = [name for name in PARTS if name in wanted and callable(getattr(module, name, None))]
        if not fns:
            print(f"error: {path} defines no usable {', '.join(sorted(wanted))}", file=sys.stderr)
            failures += 1
            continue
        print(f"day {path.stem}")
        data = day_input(path, args.test)
        for name in fns:
            try:
                total += run_part(getattr(module, name), name, data)
            except Exception as exc:  # keep running remaining parts/days
                print(f"error: day {path.stem} {name} failed: {exc}", file=sys.stderr)
                failures += 1
            print()

    print(f"\ntotal time: {format_time(total)}")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
