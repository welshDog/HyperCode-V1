"""Run with python -m unittest discover -s scripts -p test_hypercore_interpreter.py."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).with_name("HYPERCORE_INTERPRETER.py")


class ReferenceCLITests(unittest.TestCase):
    def run_program(self, source, data=b""):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "demo.hypercore")
            args = [sys.executable, "-X", "utf8", str(RUNNER)]
            if source is not None:
                args.append(str(path))
                if source != b"":
                    path.write_bytes(source.encode() if isinstance(source, str) else source)
            return subprocess.run(args, input=data, capture_output=True, timeout=5, cwd=folder)

    def test_diagnostics(self):
        cases = [
            (None, 2, "one program file", "hello.hypercore"),
            (b"", 1, "Cannot find", "Check the filename"),
            (b"\xff", 1, "Cannot read", "Save the program as UTF-8"),
            ("\n[flow:]", 1, "2:7", "[flow:start]"),
            ("[jump:1]", 1, "1:7", "[jump:start]"),
            ("[zero?jump:end", 1, "1:15", "[zero?jump:end]"),
            ("[flow:start][flow:start]", 1, "defined twice", "Rename one"),
            ("[jump:finish]", 1, "Cannot find label", "Add [flow:finish]"),
            ("[flow:start][jump:strat]", 1, "Cannot find label", "Did you mean 'start'?"),
            ("🧠+]", 1, "instruction 3", "remove this ']'"),
            ("+[[]", 1, "instruction 2", "Add ']'"),
        ]
        for source, code, message, hint in cases:
            with self.subTest(source=source):
                result = self.run_program(source)
                self.assertEqual(result.returncode, code)
                self.assertEqual(result.stdout, b"")
                stderr = result.stderr.decode()
                self.assertIn(message, stderr)
                self.assertIn(hint, stderr)
                self.assertNotIn("Traceback", stderr)

    def test_programs(self):
        cases = [
            ("🧠++++++++[>+++++++++<-]>.🎯", b"", b"H"),
            ("++++++++[>+++++++++<-]>.>+++[<+++++++++++>-]<.", b"", b"Hi"),
            ("🧠[flow:s][[+].]🎯,.", b"A", b"A"),
            ("++[>+++[>++++<-]<-]>>.", b"", b"\x18"),
            ("[flow:read]📊,[zero?jump:end].[jump:read][flow:end]🎯", b"OK\0NO", b"OK"),
            ("[flow:read],[zero?jump:end].[jump:read][flow:end]", b"OK", b"OK"),
            ("[jump:last]+.[flow:last]", b"", b""),
            ("\ufeff# Ignore +. and [jump:missing]\n<-.>.", b"", "ÿ\0".encode()),
            ("+ [zero?jump:done] . [flow:done]", b"", b"\x01"),
            ("#. [ \n", b"", b""),
        ]
        for source, data, expected in cases:
            with self.subTest(source=source, data=data):
                result = self.run_program(source, data)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, b"")
                self.assertEqual(result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
