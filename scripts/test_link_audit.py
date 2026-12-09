import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

AUDITOR = pathlib.Path(__file__).with_name("link_audit.py").resolve()

class LinkAuditTests(unittest.TestCase):
    def test_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args])
            git("init", "-q")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            for name, body in {
                "README.md": "[ok](docs/a.md)\n[dir](docs/)\n[root](/docs/a.md)\n[space](docs/a%20b.md)\n[bad](docs/A.md)\n[anchor](#heading)\n[external](https://example.invalid)\n~~~\n[ignored](missing.md)\n~~~\n",
                "docs/a.md": "[parent](../README.md)\n`../README.md`\n`./a.md`\n`../missing.md`\n# Heading\n[valid](#heading)\n[ref]: ../README.md\n",
                "docs/a b.md": "",
                "research/old.md": "[historical](missing.md)\n",
            }.items():
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(body, encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "fixture")
            cmd = [sys.executable, str(AUDITOR), "HEAD"]
            run = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, check=True)
            report = json.loads(run.stdout)
            self.assertEqual(report["documents"], 4)
            self.assertEqual(report["checked"], 8)
            self.assertEqual(report["external_unchecked"], 1)
            self.assertEqual(report["fragments_unchecked"], 0)
            self.assertEqual(report["anchor_checked"], 2)
            self.assertEqual(report["reference_definitions"], 1)
            self.assertEqual([(f["target"], f["reason"]) for f in report["advisory"]],
                             [("#heading", "approximate_anchor_unresolved"), ("../missing.md", "informal_filename_unresolved")])
            self.assertEqual([(f["target"], f["category"]) for f in report["findings"]],
                             [("docs/A.md", "active"), ("missing.md", "historical")])
            strict = subprocess.run(cmd + ["--strict"], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(strict.returncode, 1)
            self.assertEqual(json.loads(strict.stdout), report)
            (root / "README.md").write_text("", encoding="utf-8")
            pinned = subprocess.check_output(cmd, cwd=tmp, text=True)
            self.assertEqual(json.loads(pinned), report)

if __name__ == "__main__":
    unittest.main()
