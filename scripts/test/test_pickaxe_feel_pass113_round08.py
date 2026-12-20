"""Pickaxe feel pass 113 round 08: doc lists every left fault with file, line, wrong text and owner action (TEST ONLY)."""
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
class PickaxeFeelPass113Round08Test(unittest.TestCase):
    def test_round_08_left_list(self):
        pre(self)
        d = txt(DOC)
        for needle in ("projects/hidden-gems-beta/src/client/FootIK.luau", "line 226", "Expected <eof>, got 'end'", "projects/hidden-gems-beta/src/client/Locomotion.luau", "line 50", "Expected 'then' when parsing if then else expression, got ')'", "projects/hidden-gems-beta/src/client/PlayerMoves.luau", "line 611", "projects/hidden-gems/Client/FootIK.luau", "projects/hidden-gems/Client/Locomotion.luau"):
            self.assertIn(needle, d)
if __name__ == "__main__":
    unittest.main()
