import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GATE = Path(__file__).with_name("docs_gate.py").resolve()

class GateTests(unittest.TestCase):
    def run_case(self, files, expected, base="HEAD~1"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)
            git("init")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            git("commit", "--allow-empty", "-m", "baseline")
            for name, body in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
            git("add", ".")
            git("commit", "-m", "fixture")
            result = subprocess.run([sys.executable, str(GATE), base], cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode == 0, expected, result.stdout + result.stderr)

    def test_valid(self):
        self.run_case({"README.md": "[spec](spec/a.md)\n", "spec/a.md": "Atomic acceptance.\n"}, True)
    def test_legacy(self):
        for phrase in ("all state is reconstructed", "validation defines reality", "server is the source of truth"):
            with self.subTest(phrase=phrase):
                self.run_case({"README.md": phrase}, False)
    def test_historical(self):
        self.run_case({"research/old.md": "validation defines reality"}, True)
    def test_fenced(self):
        self.run_case({"README.md": "```text\nvalidation defines reality\n```\n"}, True)
    def test_missing(self):
        self.run_case({"README.md": "[missing](missing.md)"}, False)
    def test_unclosed(self):
        self.run_case({"README.md": "~~~text\nexample"}, False)
    def test_invalid_base(self):
        self.run_case({"README.md": "Valid"}, False, "nonexistent-ref")
    def test_directory(self):
        self.run_case({"README.md": "[spec](spec/)","spec/a.md":"Valid"}, True)

if __name__ == "__main__":
    unittest.main()
