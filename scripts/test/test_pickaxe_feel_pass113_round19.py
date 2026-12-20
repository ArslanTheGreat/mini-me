"""Pickaxe feel pass 113 round 19: ledger has 20 pickaxe feel pass 113 TEST ONLY rows (TEST ONLY)."""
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
class PickaxeFeelPass113Round19Test(unittest.TestCase):
    def test_round_19_ledger(self):
        pre(self)
        ledger = txt(ROOT / "docs/PROOF-LEDGER.md")
        rows = [l for l in ledger.splitlines() if l.startswith("| pickaxe feel pass 113 |")]
        self.assertEqual(len(rows), 20)
        self.assertTrue(all("| TEST ONLY |" in l for l in rows))
        self.assertTrue(all("| 113 |" not in l for l in rows))
        self.assertEqual(sum(1 for l in rows if l.startswith("| pickaxe feel pass 113 |")), 20)
if __name__ == "__main__":
    unittest.main()
