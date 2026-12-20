"""Measure fresh DuelCode validators on the same UTF-8 Markdown files.

Run from the repository root with Python 3.8+ (standard library only):
    python hypercode/benchmarks/bench_ultra.py --lines 5000 --repeat 7

To compare revisions, save the original src/duelcode/ultra_validator.py from
a trusted checkout before applying the change, then append:
    --baseline /path/to/original/ultra_validator.py

Each timed run loads the file, constructs a new validator and calls validate_all.
This exercises cold per-document caches. Previously, boolean rules built lists
of all matching lines for each alternative. They now scan once per rule and
stop at the first match. Rules that need line numbers still collect every hit.
The benchmark warms each implementation once and compares full diagnostics
(including line numbers) before printing median wall times. File generation,
module imports and output checks are outside the timed region.
"""

import argparse
from pathlib import Path
from runpy import run_path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter


CURRENT = Path(__file__).resolve().parents[1] / "src" / "duelcode" / "ultra_validator.py"
MARKERS = [
    "→",
    "### Exercise",
    "## Objectives",
    "- [ ] Try the sample",
    "## Summary",
    "## Next Steps",
    "## Glossary",
    "## See Also",
    "## FAQ",
    "## Thanks",
    "<details>",
]


def diagnostics(results):
    return [(r.message, r.severity.name, r.line, r.col, r.suggestion) for r in results]


def measure(path, versions, repeat):
    expected = None
    times = {name: [] for name, _ in versions}
    for trial in range(repeat + 1):
        # Alternate the run order to reduce bias from background load.
        order = reversed(versions) if trial % 2 else versions
        for name, validator in order:
            start = perf_counter()
            results = validator(str(path)).validate_all()
            elapsed = perf_counter() - start
            if trial:
                times[name].append(elapsed)
            if expected is None:
                expected = diagnostics(results)
            elif diagnostics(results) != expected:
                raise RuntimeError(f"Diagnostics differ on {path.name} ({name})")
    return {name: median(samples) * 1000 for name, samples in times.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="Trusted original validator file")
    parser.add_argument("--lines", type=int, default=5000)
    parser.add_argument("--repeat", type=int, default=7)
    args = parser.parse_args()
    if args.lines <= len(MARKERS) or args.repeat < 1:
        parser.error(f"Use at least {len(MARKERS) + 1} lines and one repeat")

    versions = []
    if args.baseline:
        versions.append(("before", run_path(str(args.baseline))["DuelCodeUltraValidator"]))
    versions.append(("current", run_path(str(CURRENT))["DuelCodeUltraValidator"]))

    lines = [
        f"Step {i}: inspect the current value and run the example." for i in range(args.lines)
    ]
    lines[len(lines) // 2] = "![](diagram.png)"
    print(f"{args.lines} lines, median of {args.repeat} runs")
    with TemporaryDirectory() as folder:
        cases = [("absent", None), ("early", 0), ("late", len(lines) - len(MARKERS))]
        for case, offset in cases:
            document = lines.copy()
            if offset is not None:
                document[offset : offset + len(MARKERS)] = MARKERS
            path = Path(folder) / f"{case}.md"
            path.write_text("\n".join(document), encoding="utf-8")
            ms = measure(path, versions, args.repeat)
            report = ", ".join(f"{name} {value:.2f} ms" for name, value in ms.items())
            if args.baseline:
                report += f", {ms['before'] / ms['current']:.2f}x speedup"
            print(f"{case}: {report}")


if __name__ == "__main__":
    main()
