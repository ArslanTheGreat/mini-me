"""Pickaxe feel pass 113 round 20: close-out has queue entry, Central BUCK heading and count mirror matching README (TEST ONLY)."""
from __future__ import annotations
import hashlib, importlib.util, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/PARSE-AUDIT.md"
SCRIPT = ROOT / "scripts/test/luau_parse_audit.py"
LOG = ROOT / "captures/pickaxe-feel-pass113/luau-parse-audit.log"
BETA = ROOT / "projects/hidden-gems-beta"
MAP = ROOT / "projects/hidden-gems"
def txt(p: Path) -> str:
    return p.read_text(encoding="utf-8")
def pre(t):
    t.assertTrue(DOC.exists(), "docs/PARSE-AUDIT.md missing")
    t.assertTrue(SCRIPT.exists(), "scripts/test/luau_parse_audit.py missing")
    t.assertTrue(LOG.exists(), "captures/pickaxe-feel-pass113/luau-parse-audit.log missing")
def load_script():
    spec = importlib.util.spec_from_file_location("luau_parse_audit", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
class PickaxeFeelPass113Round20Test(unittest.TestCase):
    def test_round_20_closeout(self):
        pre(self)
        d = txt(DOC)
        queue = txt(ROOT / "plans/QUEUE-REPO.md")
        self.assertIn("## Pickaxe feel pass 113", queue)
        self.assertIn("PARSE-AUDIT.md", queue)
        first = txt(ROOT / "BOARD-BUFFY.md")
        top = first[first.index("### ["):]
        self.assertIn("from: buck", top.splitlines()[0].lower())
        self.assertIn("CST", top.splitlines()[0])
        self.assertIn("PARSE-AUDIT.md", top.split("\n\n")[1])
        readme = txt(ROOT / "README.md")
        m = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertTrue(m)
        count = m.group(1)
        self.assertIn(f"Count mirror is {count}", d)
        self.assertIn("proof_ledger.py --check", d)
        self.assertIn("queue_check", d)
if __name__ == "__main__":
    unittest.main()
