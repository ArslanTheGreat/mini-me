"""Pickaxe feel pass 113 round 03: capture log records 553 files, 548 clean, 5 failing and 0 skipped (TEST ONLY)."""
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
class PickaxeFeelPass113Round03Test(unittest.TestCase):
    def test_round_03_summary(self):
        pre(self)
        log = txt(LOG)
        self.assertIn("SUMMARY total=553 checked=553 clean=548 failing=5 skipped=0 parser=luau-analyze", log)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("CLEAN ")), 548)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("FAIL ")), 5)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("SKIP:")), 0)
if __name__ == "__main__":
    unittest.main()
