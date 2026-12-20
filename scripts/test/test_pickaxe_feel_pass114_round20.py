"""Pickaxe feel pass 114 round 20: close-out has queue entry, Central BUCK heading and mirror (TEST ONLY)."""
from __future__ import annotations
import hashlib, importlib.util, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/MODULE-AUDIT.md"
SCRIPT = ROOT / "scripts/test/luau_module_audit.py"
RUNNER = ROOT / "scripts/luau_audits.py"
LOG = ROOT / "captures/pickaxe-feel-pass114/module-audit.log"
COMBINED_LOG = ROOT / "captures/pickaxe-feel-pass114/luau-audits.log"
SUMMARY = "SUMMARY files=553 clean_modules=547 fault_modules=6 requires_checked=938 dynamic_skipped=21 external=2 faults=5 missing=4 case=0 duplicate=1 fixed=0 left=5 unused=225"

def txt(p: Path) -> str:
    return p.read_text(encoding="utf-8")

def pre(t):
    t.assertTrue(DOC.exists(), "docs/MODULE-AUDIT.md missing")
    t.assertTrue(SCRIPT.exists(), "scripts/test/luau_module_audit.py missing")
    t.assertTrue(RUNNER.exists(), "scripts/luau_audits.py missing")
    t.assertTrue(LOG.exists(), "captures/pickaxe-feel-pass114/module-audit.log missing")

def load_script():
    spec = importlib.util.spec_from_file_location("luau_module_audit", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class PickaxeFeelPass114Round20Test(unittest.TestCase):
    def test_round_20_closeout(self):
        pre(self)
        d = txt(DOC)
        queue = txt(ROOT / "plans/QUEUE-REPO.md")
        self.assertIn("## Pickaxe feel pass 114", queue)
        self.assertIn("MODULE-AUDIT.md", queue)
        board = txt(ROOT / "BOARD-BUFFY.md")
        top = board[board.index("### ["):]
        self.assertIn("from: buck", top.splitlines()[0].lower())
        self.assertIn("CST", top.splitlines()[0])
        self.assertIn("MODULE-AUDIT.md", top.split("\n\n")[1])
        readme = txt(ROOT / "README.md")
        m = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertTrue(m)
        self.assertIn(f"Count mirror is {m.group(1)}", d)
        self.assertIn("proof_ledger.py --check", d)
        self.assertIn("queue_check", d)

if __name__ == "__main__":
    unittest.main()
