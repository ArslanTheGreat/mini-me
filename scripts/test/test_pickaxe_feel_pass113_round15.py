"""Pickaxe feel pass 113 round 15: audit script defaults its log to the pass 113 capture path (TEST ONLY)."""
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
class PickaxeFeelPass113Round15Test(unittest.TestCase):
    def test_round_15_default_log(self):
        pre(self)
        text = txt(SCRIPT)
        self.assertIn("captures/pickaxe-feel-pass113/luau-parse-audit.log", text)
        self.assertIn("projects/hidden-gems-beta", text)
        self.assertIn("projects/hidden-gems", text)
        self.assertIn("exit 1", text.lower())
if __name__ == "__main__":
    unittest.main()
