"""Pickaxe feel pass 113 round 14: audit script reports clean or failing with line and reason per file (TEST ONLY)."""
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
class PickaxeFeelPass113Round14Test(unittest.TestCase):
    def test_round_14_reporting(self):
        pre(self)
        mod = load_script()
        self.assertTrue(callable(mod.find_parser))
        self.assertTrue(callable(mod.audit))
        text = txt(SCRIPT)
        self.assertIn("clean ", text.lower())
        self.assertIn("SyntaxError", text)
        self.assertIn("SUMMARY total=", text)
        self.assertIn("args.log", text)
        log = txt(LOG)
        self.assertTrue(log.splitlines()[0].startswith("#"))
        for line in log.splitlines():
            if line.startswith("CLEAN "):
                self.assertTrue(line.endswith(".luau"))
            elif line.startswith("FAIL "):
                self.assertRegex(line, r"^FAIL \S+\.luau:\d+:\d+ SyntaxError: .+$")
if __name__ == "__main__":
    unittest.main()
