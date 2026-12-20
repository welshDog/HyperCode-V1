"""Regression checks for both copies of the DuelCode validator."""

from pathlib import Path
from runpy import run_path

import pytest


SRC = Path(__file__).resolve().parents[1] / "src"


@pytest.fixture(params=["duelcode/ultra_validator.py", "ultra_validator.py"])
def validator(request, tmp_path):
    validator_type = run_path(str(SRC / request.param))["DuelCodeUltraValidator"]

    def make(text):
        document = tmp_path / "tutorial.md"
        document.write_text(text, encoding="utf-8")
        return validator_type(str(document))

    return make


def test_find_lines_keeps_all_original_lines_and_caches_misses(validator):
    doc = validator("One\nTwO\n\ntwo\nTwO\n")
    matches = doc._find_lines(r"^TWO$")
    assert matches == [(2, "TwO"), (4, "two"), (5, "TwO")]
    assert doc._find_lines(r"^TWO$") is matches
    assert doc._find_lines(r"^$") == [(3, ""), (6, "")]
    missing = doc._find_lines("absent")
    assert missing == []
    assert doc._find_lines("absent") is missing


def test_presence_short_circuits_without_truncating_line_results(validator):
    doc = validator("## Summary\n## SUMMARY")
    patterns = [r"##\s+conclusion", r"##\s+summary"]

    def first_line_only():
        yield "## Summary"
        pytest.fail("search continued past the first matching line")

    lines = doc.lines
    doc.lines = first_line_only()
    assert doc._has_any_pattern(patterns)
    assert doc._has_any_pattern(patterns)  # No second scan on a cache hit.
    doc.lines = lines
    assert doc._find_lines(patterns[1]) == [(1, "## Summary"), (2, "## SUMMARY")]


def test_cached_absence_never_rescans_or_hides_another_group(validator):
    doc = validator("## Summary")
    assert not doc._has_any_pattern(["glossary", "faq"])
    assert doc._has_any_pattern(["glossary", "summary"])

    def unexpected_scan():
        pytest.fail("the negative result should have been cached")
        yield

    doc.lines = unexpected_scan()
    assert not doc._has_any_pattern(["glossary", "faq"])


def test_sections_cannot_match_across_lines(validator):
    doc = validator("## Learning\nObjectives\n##\nSummary\n## See\nAlso")
    doc.validate_has_learning_objectives()
    doc.validate_has_conclusion()
    doc.validate_has_see_also()
    assert len(doc.results) == 3
    assert not doc._has_any_pattern([])


def test_validation_preserves_warnings_and_line_numbers_on_repeat(validator):
    doc = validator(
        "→\n**eXeRcIsE**\n## 🎯 Learning Objectives\n☑\n### SUMMARY\n"
        "## Next Steps\n## Terminology\n## Further Reading\nWhy?\n"
        "## Thanks\n<details>\n![](a.png)\n![alt](b.png)\n![](c.png)"
    )
    for _ in range(2):
        assert [(r.message, r.severity.name, r.line) for r in doc.validate_all()] == [
            ("Image missing alt text", "WARNING", 12),
            ("Image missing alt text", "WARNING", 14),
        ]
