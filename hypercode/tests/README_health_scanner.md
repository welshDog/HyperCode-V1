# Local health scanner tests

Run these commands from the repository root in a Python virtual environment.

```sh
python -m pip install "pytest>=7" "pytest-cov>=3"
python -m pytest -q hypercode/tests/test_local_health_scanner.py --cov=src.utils.local_health_scanner --cov-branch --cov-report=term-missing --cov-fail-under=80
```

The suite uses pytest's temporary directories to build real projects. It needs
no network access after setup. The coverage gate applies to the local scanner
alone and includes branch coverage. The tests call `main()` directly, so the
script entry guard can appear in the missing lines.

## What the suite checks

- The scanner resolves `src/`, `docs/` and `tests/` relative to the HyperCode
  project. It visits nested Python files and skips caches and virtual environments.
- Source metrics handle Unicode, blank lines, TODO comments, nested definitions,
  async functions and methods. A syntax error in one file leaves valid files
  available for analysis. An unreadable UTF-8 file produces a path-specific error.
- The documentation checks identify missing root files. Test discovery accepts
  nested `test_*.py` files and reports an absent or empty test suite.
- The report prints actionable recommendations, distinguishes a clean run from
  one with errors, and recommends more documentation below 80%.

## Interpreting the two percentages

The coverage gate above measures which scanner statements and branches the tests
execute. The scanner's own **docstring coverage** measures documented classes and
functions divided by all such definitions across the project. For example, one
documented class and two undocumented functions give 33.3% in the report.
A project with no definitions reports 0.0%.
