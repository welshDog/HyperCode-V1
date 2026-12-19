"""Offline tests for the Space import helper and its command-line interface."""

import json
import runpy
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "src" / "utils" / "import-helper.py"
SpaceImportHelper = runpy.run_path(str(SCRIPT))["SpaceImportHelper"]


@pytest.fixture
def helper(tmp_path):
    return SpaceImportHelper(tmp_path)


@pytest.fixture
def document():
    return {"title": "Notes", "content": "Sample text.", "tags": ["user-guide"]}


@pytest.fixture
def cli(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*args):
        monkeypatch.setattr(sys, "argv", [str(SCRIPT), *args])
        try:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        except SystemExit as exit_status:
            return exit_status.code, capsys.readouterr().out
        return 0, capsys.readouterr().out

    return run


@pytest.mark.parametrize(
    "field,value,error",
    [
        ("title", "ab", "min 3 chars"),
        ("title", 12, "Title"),
        ("content", "too short", "min 10 chars"),
        ("content", None, "content"),
        ("tags", [], "tags"),
        ("tags", "docs", "list"),
        ("tags", ["docs", 1], "strings"),
        ("tags", ["has space"], "spaces"),
        ("tags", ["UPPER"], "lowercase"),
        ("tags", ["tag"] * 11, "1-10"),
        ("url", 42, "URL"),
    ],
)
def test_field_errors(helper, document, field, value, error):
    document[field] = value
    valid, message = helper.validate_document(document)
    assert not valid
    assert error in message


def test_collect_all_invalid_rows_in_order(helper, document):
    helper.documents = [None, document, {"title": "Missing content"}, 5]
    valid, errors = helper.validate_all()
    assert not valid
    assert len(errors) == 3
    assert "Document 0" in errors[0] and "object" in errors[0]
    assert "Document 2" in errors[1] and "content" in errors[1]
    assert "Document 3" in errors[2] and "object" in errors[2]


@pytest.mark.parametrize(
    "raw,reason",
    [
        (b"{", "JSON"),
        (b"\xff", "UTF-8"),
        (b"null", "documents"),
        (b"[]", "documents"),
        (b"{}", "documents"),
        (b'{"documents":{}}', "list"),
        (b'{"documents":null}', "list"),
    ],
)
def test_reject_invalid_template(cli, raw, reason):
    Path("input.json").write_bytes(raw)
    status, output = cli("validate", "input.json")
    assert status != 0
    assert "valid and ready" not in output
    assert reason in output


@pytest.mark.parametrize("command", ["validate", "report"])
def test_invalid_tags_show_the_validation_error(cli, document, command):
    document["tags"] = ["docs", 1]
    data = json.dumps({"documents": [document]})
    Path("input.json").write_text(data, encoding="utf-8")
    status, output = cli(command, "input.json")
    assert status != 0
    assert "Document 0 ('Notes'): All tags must be strings" in output
    assert "Total Tags" not in output


def test_report_skips_statistics_when_content_is_null(cli, document):
    document["content"] = None
    data = json.dumps({"documents": [document]})
    Path("input.json").write_text(data, encoding="utf-8")
    status, output = cli("report", "input.json")
    assert status != 0
    assert "Empty required field: content" in output
    assert "Total Content Size" not in output


def test_empty_list_is_valid(cli):
    Path("input.json").write_text('{"documents":[]}', encoding="utf-8")
    status, output = cli("validate", "input.json")
    assert status == 0
    assert "valid and ready" in output


def test_report_counts_each_document_once_per_tag(cli, document):
    second = {
        "title": "Café",
        "content": "More notes.",
        "tags": ["user-guide", "docs", "docs"],
        "url": "https://example.org/notes",
    }
    data = json.dumps({"documents": [document, second]})
    Path("input.json").write_text(data, encoding="utf-8")
    status, report = cli("report", "input.json")
    assert status == 0
    assert "Total Documents: 2" in report
    assert "Total Tags: 2" in report
    assert "Total Content Size: 23 characters" in report
    assert "Documents with URLs: 1" in report
    docs = report.index("docs: 1 document(s)")
    assert docs < report.index("user-guide: 2 document(s)")
    assert report.index("1. Notes") < report.index("2. Café")
    assert "URL: https://example.org/notes" in report


def test_missing_file(cli):
    status, output = cli("report", "missing.json")
    assert status == 1
    assert "File not found" in output


def test_directory_instead_of_template(cli):
    status, output = cli("report", ".")
    assert status == 1
    assert "Cannot read template" in output


def test_missing_path(cli):
    status, output = cli("validate")
    assert status == 2
    assert "specify template file" in output


def test_unknown_command(cli):
    status, output = cli("unknown")
    assert status == 2
    assert "Unknown command" in output


def test_usage_shows_script_name(cli):
    status, output = cli()
    assert status == 0
    assert f"{SCRIPT.name} report" in output


@pytest.mark.parametrize(
    "command,output_file",
    [
        ("generate-instructions", "FILL_TEMPLATE_GUIDE.md"),
        ("generate-script", "import_space.py"),
    ],
)
def test_cannot_write_generated_file(cli, command, output_file):
    Path(output_file).mkdir()
    status, output = cli(command)
    assert status == 1
    assert "Failed to create" in output


def test_generated_instructions_and_script(cli):
    assert cli("generate-instructions")[0] == 0
    guide = Path("FILL_TEMPLATE_GUIDE.md").read_text(encoding="utf-8")
    assert "import-helper.py validate perplexity_space_import_template.json" in guide
    assert cli("generate-script")[0] == 0
    compile(Path("import_space.py").read_bytes(), "import_space.py", "exec")
