"""Run both DuelCode entry points without touching tracked test reports."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


SOURCE = Path(__file__).resolve().parents[2] / "hypercode" / "src"


@pytest.fixture(params=[SOURCE, SOURCE / "duelcode"], ids=["src", "duelcode"])
def suite(request, tmp_path):
    root = tmp_path / "tutorial files"
    root.mkdir()
    patterns = ("test_framework.py", "ultra_validator.py", "tutorial-*.md", "TEMPLATE-*.md")
    for pattern in patterns:
        for source in request.param.glob(pattern):
            shutil.copyfile(source, root / source.name)
    return root


def run_suite(root, *args):
    return subprocess.run(
        [sys.executable, str(root / "test_framework.py"), *args],
        cwd=root.parent,
        env={**os.environ, "PYTHONUTF8": "1"},
        capture_output=True,
        encoding="utf-8",
        timeout=30,
    )


def report(root):
    return json.loads((root / "test-report.json").read_text(encoding="utf-8"))


def test_default_run_checks_each_tutorial_and_template_once(suite):
    result = run_suite(suite)
    assert result.returncode == 0, result.stdout + result.stderr
    names = [entry["test_case"]["name"] for entry in report(suite)["tests"]]
    expected = ["Validator Integrity Test"]
    expected.extend(p.name for p in suite.glob("tutorial-*.md"))
    expected.extend("Template Test: " + p.name for p in suite.glob("TEMPLATE-*.md"))
    assert sorted(names) == sorted(expected)


def test_explicit_path_keeps_info_count(suite):
    tutorial = suite / "tutorial-02-variables.md"
    result = run_suite(suite, "--duelcode-dir", str(suite), "--file", str(tutorial))
    assert result.returncode == 0, result.stdout + result.stderr
    (entry,) = report(suite)["tests"]
    assert entry["actual_info"] > 0
    assert f'INFOS ({entry["actual_info"]}):' in entry["output"]


def test_validator_failure_cannot_pass_as_zero_findings(suite):
    (suite / "ultra_validator.py").unlink()
    result = run_suite(
        suite, "--duelcode-dir", str(suite), "--file", str(suite / "tutorial-02-variables.md")
    )
    assert result.returncode == 1
    data = report(suite)
    assert data["summary"]["failed"] == 1
    assert "ultra_validator.py" in data["tests"][0]["output"]


def test_untagged_template_fence_still_fails_the_suite(suite):
    template = suite / "TEMPLATE-NEW-TUTORIAL.md"
    template.write_text("# Tutorial\n\n```\nexample\n```\n", encoding="utf-8")
    result = run_suite(suite)
    assert result.returncode == 1
    failures = [
        entry["test_case"]["name"] for entry in report(suite)["tests"]
        if entry["actual_errors"]
    ]
    assert failures == ["Template Test: TEMPLATE-NEW-TUTORIAL.md"]
