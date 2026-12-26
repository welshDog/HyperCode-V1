"""Both enhanced-validator entry points should offer the same actionable repairs."""

import pytest

from src import enhanced_validator
from src.duelcode import enhanced_validator as packaged_validator


@pytest.fixture(params=[enhanced_validator, packaged_validator], ids=["script", "package"])
def validator(request, tmp_path):
    module = request.param

    def make(markdown):
        path = tmp_path / "lesson.md"
        path.write_text(markdown, encoding="utf-8")
        return module.DuelCodeEnhancedValidator(str(path))

    return module, make


OBJECTIVES = "## 🎯 Learning Objectives"
CHECKLIST = "## 📋 Before You Start"
TASKS = "- [ ] Install Python\n- [ ] Open a terminal\n- [ ] Run the example"


@pytest.mark.parametrize(
    "rule, heading, example",
    [
        ("validate_has_learning_objectives", OBJECTIVES, "- [ ] Run"),
        ("validate_has_checklist", CHECKLIST, "- [ ] Install"),
    ],
)
def test_missing_section_shows_a_pasteable_heading_and_item(validator, rule, heading, example):
    module, make = validator
    lesson = make("# First steps")
    getattr(lesson, rule)()
    (result,) = lesson.results
    assert result.severity == module.Severity.ERROR
    assert heading in result.message
    assert "3" in result.message and example in result.message
    assert result.line is None and result.col is None


@pytest.mark.parametrize(
    "rule, heading, next_heading",
    [
        ("validate_has_learning_objectives", OBJECTIVES, CHECKLIST),
        ("validate_has_checklist", CHECKLIST, "## Part 1: Practice"),
    ],
)
def test_short_list_does_not_borrow_items_from_the_next_section(
    validator, rule, heading, next_heading
):
    module, make = validator
    lesson = make(f"# Intro\n{heading}\n- [ ] Open a file\n- [ ]  \n{next_heading}\n{TASKS}")
    getattr(lesson, rule)()
    (result,) = lesson.results
    assert result.severity == module.Severity.WARNING
    assert result.line == 1 and result.col == 1
    assert "1 of 3" in result.message and "Add 2" in result.message
    assert "- [ ] " in result.message


def test_code_sample_is_not_a_checklist_item(validator):
    _, make = validator
    lesson = make(f"{CHECKLIST}\n- [x] Open\n- [ ] Read\n```markdown\n{TASKS}\n```")
    lesson.validate_has_checklist()
    (result,) = lesson.results
    assert "2 of 3" in result.message and "Add 1 more item." in result.message


@pytest.mark.parametrize("marker", ["[ ]", "[x]", "✅"])
def test_complete_sections_match_tutorial_and_template_styles(validator, marker):
    _, make = validator
    items = TASKS.replace("[ ]", marker)
    lesson = make(f"{OBJECTIVES}\n{items}\n{CHECKLIST} (Checklist)\n{TASKS}")
    lesson.validate_has_learning_objectives()
    lesson.validate_has_checklist()
    assert not lesson.results


def test_language_hint_only_points_to_opening_fence(validator, capsys):
    module, make = validator
    lesson = make("```\nprint(1)\n```\n```python\nprint(2)\n```")
    lesson.validate_code_blocks_have_language()
    (result,) = lesson.results
    assert result.severity == module.Severity.ERROR
    assert "```python" in result.message and "opening" in result.message
    module.print_validation_results(lesson.results)
    assert "line 1:1" in capsys.readouterr().out


def test_long_line_names_its_size_and_points_to_the_indented_code(validator, capsys):
    module, make = validator
    lesson = make("```text\n" + "a" * 100 + "\n  " + "b" * 99 + "\n```")
    lesson.validate_code_quality()
    (result,) = lesson.results
    assert result.severity == module.Severity.WARNING
    assert "101" in result.message and "100" in result.message
    assert "split" in result.message.lower()
    module.print_validation_results(lesson.results)
    assert "line 3:3" in capsys.readouterr().out
