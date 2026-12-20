"""Pickaxe feel pass 113 round 18: doc states TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish (TEST ONLY)."""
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
class PickaxeFeelPass113Round18Test(unittest.TestCase):
    def test_round_18_test_only(self):
        pre(self)
        d = txt(DOC)
        for needle in ("TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish"):
            self.assertIn(needle, d)
        self.assertIn("Boofy's HUD files untouched", d)
        self.assertIn("mine files untouched", d)
        self.assertIn("card art", d)
        self.assertIn("Gemkin data", d)
        self.assertIn("ladder", d)
if __name__ == "__main__":
    unittest.main()
