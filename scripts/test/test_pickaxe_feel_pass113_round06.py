"""Pickaxe feel pass 113 round 06: doc has three lists: clean files with count, fixed faults and faults left (TEST ONLY)."""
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
class PickaxeFeelPass113Round06Test(unittest.TestCase):
    def test_round_06_three_lists(self):
        pre(self)
        d = txt(DOC)
        self.assertIn("## Clean files (548)", d)
        self.assertIn("## Faults fixed in this pass (0)", d)
        self.assertIn("## Faults left for the owner (5)", d)
        self.assertIn("231 clean files in `projects/hidden-gems-beta`", d)
        self.assertIn("317 clean files in `projects/hidden-gems`", d)
        self.assertIn("548 clean files in all", d)
if __name__ == "__main__":
    unittest.main()
