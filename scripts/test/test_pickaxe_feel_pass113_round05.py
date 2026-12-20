"""Pickaxe feel pass 113 round 05: log names the five movement parse faults with line and reason (TEST ONLY)."""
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
class PickaxeFeelPass113Round05Test(unittest.TestCase):
    def test_round_05_faults(self):
        pre(self)
        log = txt(LOG)
        expected = [
            "FAIL projects/hidden-gems-beta/src/client/FootIK.luau:226:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems-beta/src/client/Locomotion.luau:50:97 SyntaxError: Expected 'then' when parsing if then else expression, got ')'",
            "FAIL projects/hidden-gems-beta/src/client/PlayerMoves.luau:611:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems/Client/FootIK.luau:226:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems/Client/Locomotion.luau:50:97 SyntaxError: Expected 'then' when parsing if then else expression, got ')'",
        ]
        for line in expected:
            self.assertIn(line, log)
        self.assertNotIn("FAIL projects/hidden-gems/Client/PlayerMoves.luau", log)
if __name__ == "__main__":
    unittest.main()
