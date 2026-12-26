"""Exercise the local scanner with isolated, real project trees."""

from pathlib import Path

import pytest

from src.utils import local_health_scanner as health


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Build a minimal healthy project, with no Python sources yet."""
    monkeypatch.setattr(health, "PROJECT_ROOT", tmp_path)
    for attr, name in (("SRC_DIR", "src"), ("DOCS_DIR", "docs"), ("TEST_DIR", "tests")):
        directory = tmp_path / name
        directory.mkdir()
        monkeypatch.setattr(health, attr, directory)
    for name in ("README.md", "CONTRIBUTING.md", "LICENSE"):
        (tmp_path / name).touch()
    (tmp_path / "tests/test_example.py").touch()
    return tmp_path


def scan():
    return health.ProjectScanner().scan_project()


def test_default_layout_points_to_project_not_scanner_directory():
    root = Path(__file__).resolve().parents[1]
    assert health.PROJECT_ROOT == root
    assert health.SRC_DIR == root / "src"
    assert health.DOCS_DIR == root / "docs"
    assert health.TEST_DIR == root / "tests"


def test_empty_source_tree_has_no_definitions_or_errors(project):
    metrics = scan()
    assert metrics["files_scanned"] == 0
    assert metrics["docstring_coverage"] == 0
    assert metrics["errors"] == []


def test_recurses_into_packages_and_skips_non_python_files(project):
    package = project / "src/package"
    package.mkdir()
    (project / "src/main.py").touch()
    (package / "nested.py").write_text("class Nested: pass")
    (package / "notes.md").write_text("class NotCode: pass")
    metrics = scan()
    assert metrics["files_scanned"] == 2
    assert metrics["class_count"] == 1


@pytest.mark.parametrize("name", [".venv", "__pycache__"])
def test_ignores_generated_directories(project, name):
    generated = project / "src" / name
    generated.mkdir()
    (generated / "invalid.py").write_text("def !")
    metrics = scan()
    assert metrics["files_scanned"] == 0
    assert metrics["errors"] == []


def test_counts_blank_lines_and_final_line_without_newline(project):
    (project / "src/main.py").write_bytes(b"x = 1\r\n\r\ny = 2")
    assert scan()["total_lines"] == 3


def test_todos_allow_mixed_case_and_optional_spaces(project):
    (project / "src/main.py").write_text("#TODO a\n# ToDo b\n# done\n#   todo c\n")
    assert scan()["todo_count"] == 3


def test_reads_utf8_source(project):
    (project / "src/main.py").write_text('def greet():\n    "Olá 🌍"\n', encoding="utf-8")
    metrics = scan()
    assert metrics["errors"] == []
    assert metrics["docstring_coverage"] == 100


def test_counts_nested_definitions_but_not_lambdas(project):
    (project / "src/main.py").write_text(
        "class Outer:\n"
        "    def method(self):\n"
        "        class Inner: pass\n"
        "        def helper(): pass\n"
        "        return lambda: helper()\n"
    )
    metrics = scan()
    assert metrics["function_count"] == 2
    assert metrics["class_count"] == 2
    assert metrics["docstring_coverage"] == 0


def test_async_functions_and_methods_participate_in_coverage(project):
    (project / "src/main.py").write_text(
        'async def fetch():\n    "Fetch data."\n'
        'class Worker:\n    "A worker."\n    async def run(self): pass\n'
    )
    metrics = scan()
    assert metrics["function_count"] == 2
    assert metrics["docstring_coverage"] == pytest.approx(200 / 3)


def test_mixed_docstrings_count_documented_definitions_once(project):
    (project / "src/main.py").write_text(
        '"Module only."\nclass Empty: pass\ndef greet():\n    "Say hello."\n'
    )
    assert scan()["docstring_coverage"] == 50


def test_coverage_weights_definitions_across_files(project):
    (project / "src/a.py").write_text('class A:\n    "Documented."\n')
    (project / "src/b.py").write_text("def b(): pass\ndef c(): pass\n")
    assert scan()["docstring_coverage"] == pytest.approx(100 / 3)


def test_syntax_error_preserves_line_counts_and_other_files(project):
    broken = project / "src/broken.py"
    broken.write_text("# TODO repair\ndef !\n")
    (project / "src/ok.py").write_text("def valid(): pass")
    metrics = scan()
    assert metrics["files_scanned"] == 2
    assert metrics["total_lines"] == 3
    assert metrics["todo_count"] == 1
    assert metrics["function_count"] == 1
    assert len(metrics["errors"]) == 1
    assert metrics["errors"][0].startswith(f"Syntax error in {broken}:")


def test_invalid_utf8_reports_the_file_without_parsing_it(project):
    broken = project / "src/broken.py"
    broken.write_bytes(b"\xff")
    metrics = scan()
    assert metrics["files_scanned"] == 1
    assert metrics["total_lines"] == 0
    assert metrics["errors"][0].startswith(f"Error processing {broken}:")


def test_missing_docs_directory_is_reported(project):
    (project / "docs").rmdir()
    assert scan()["errors"] == ["No docs/ directory found"]


@pytest.mark.parametrize("name", ["README.md", "CONTRIBUTING.md", "LICENSE"])
def test_identifies_missing_root_document(project, name):
    (project / name).unlink()
    assert scan()["errors"] == [f"Missing documentation: {name}"]


def test_detects_nested_tests(project):
    nested = project / "tests/unit"
    nested.mkdir()
    (project / "tests/test_example.py").rename(nested / "test_nested.py")
    assert scan()["errors"] == []


def test_rejects_files_outside_test_naming_pattern(project):
    (project / "tests/test_example.py").rename(project / "tests/example.py")
    assert scan()["errors"] == ["No test files found (test_*.py)"]


def test_missing_tests_directory_prompts_for_tests(project, capsys):
    (project / "tests/test_example.py").unlink()
    (project / "tests").rmdir()
    metrics = scan()
    assert metrics["errors"] == ["No tests/ directory found"]
    health.print_health_report(metrics)
    assert "Add unit tests in the tests/ directory" in capsys.readouterr().out


def test_report_lists_all_issues_and_todo_recommendation(project, capsys):
    (project / "README.md").unlink()
    (project / "LICENSE").unlink()
    (project / "src/main.py").write_text("# TODO one\n# TODO two")
    health.print_health_report(scan())
    report = capsys.readouterr().out
    assert "Missing documentation: README.md" in report
    assert "Missing documentation: LICENSE" in report
    assert "Address 2 TODO comments" in report
    assert "No critical issues" not in report


@pytest.mark.parametrize("coverage, recommend", [(79.94, True), (80.0, False)])
def test_report_formats_coverage_and_respects_threshold(project, capsys, coverage, recommend):
    metrics = scan()
    metrics["docstring_coverage"] = coverage
    health.print_health_report(metrics)
    report = capsys.readouterr().out
    assert f"Docstring Coverage: {coverage:.1f}%" in report
    assert ("Improve documentation coverage" in report) == recommend


def test_main_scans_project_and_prints_clean_report(project, capsys):
    (project / "src/main.py").write_text('def greet():\n    "Say hello."\n')
    health.main()
    report = capsys.readouterr().out
    assert "HYPERCODE PROJECT HEALTH REPORT" in report
    assert "Files Scanned: 1" in report
    assert "Functions: 1" in report
    assert "Docstring Coverage: 100.0%" in report
    assert "No critical issues found!" in report
    assert "TODO comments" not in report
    assert "Improve documentation coverage" not in report
