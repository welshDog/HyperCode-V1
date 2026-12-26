"""Exercise the file command and the REPL without installing HyperCode."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
EXAMPLES = PROJECT.parent / "examples"


def cli(*args, stdin=""):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "src.hypercode", *args],
        cwd=PROJECT,
        input=stdin,
        capture_output=True,
        encoding="utf-8",
        timeout=10,
    )


class ExampleCLI(unittest.TestCase):
    def test_example_output(self):
        for name in ("elapsed_minutes", "median_reading", "rain_barrel"):
            with self.subTest(example=name):
                path = EXAMPLES / (name + ".hc")
                _, marker, output = path.read_text(encoding="utf-8").partition(
                    "// Expected output\n"
                )
                self.assertTrue(marker)
                expected = []
                for line in output.splitlines():
                    self.assertTrue(line.startswith("// "), line)
                    expected.append(line[3:])
                self.assertTrue(expected)
                result = cli(path)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, "")
                self.assertEqual(result.stdout.splitlines(), expected)

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.hc"
            path.touch()
            result = cli(path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout + result.stderr, "")

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.hc"
            result = cli(path)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(
                result.stdout.strip(), f"Error: File not found at '{path}'"
            )
            self.assertEqual(result.stderr, "")

    def test_bad_character_stops_before_execution(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.hc"
            path.write_text("print(99); @", encoding="utf-8")
            result = cli(path)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertIn("Invalid character '@'", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

    def test_repl_recovers_after_bad_input(self):
        result = cli(stdin="@\n\nprint(7 * 6);\nexit\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Invalid character '@'", result.stdout)
        self.assertIn("> 42\n", result.stdout)
        self.assertNotIn("Traceback", result.stdout + result.stderr)
