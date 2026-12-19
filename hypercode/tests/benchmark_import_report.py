r"""Time Space reports without including file I/O or validation.

Run from the repository root with pytest and coverage installed.

    cd hypercode
    python -m coverage run --branch --include='*/src/utils/import-helper.py' \
        -m pytest -q tests/unit/test_import_helper.py
    python -m coverage report -m
    original=$(mktemp)
    git show f0c8a0d:hypercode/src/utils/import-helper.py > "$original"
    python tests/benchmark_import_report.py "$original"
    rm "$original"
    python tests/benchmark_import_report.py

Each row shows the median of seven runs. The original helper searched all
documents for every distinct tag. The new helper counts tags in one pass
and sorts the distinct keys for display. Both count a repeated tag once per
document. The old script requires Python 3.9 or newer.
"""

import runpy
import sys
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from timeit import repeat

SCRIPT = Path(__file__).resolve().parents[1] / "src" / "utils" / "import-helper.py"


def benchmark(script):
    helper_class = runpy.run_path(str(script))["SpaceImportHelper"]
    with TemporaryDirectory() as directory:
        helper = helper_class(directory)
        for size in (100, 500, 1000, 2000):
            for distinct in (1, 9, size + 1):
                helper.documents = [
                    {
                        "title": f"Record {i}",
                        "content": f"Some text in record {i}.",
                        "tags": [
                            "common",
                            "common",
                            "common" if distinct == 1 else f"tag-{i % (distinct - 1)}",
                        ],
                    }
                    for i in range(size)
                ]
                assert helper.validate_all() == (True, [])
                report = helper.generate_report()
                assert f"Total Tags: {distinct}\n" in report
                assert f"common: {size} document(s)" in report
                times = repeat(helper.generate_report, number=1, repeat=7)
                ms = median(times) * 1000
                print(f"Documents {size:4}   Tags {distinct:4}   Median {ms:8.3f} ms")


if __name__ == "__main__":
    benchmark(Path(sys.argv[1]) if len(sys.argv) > 1 else SCRIPT)
