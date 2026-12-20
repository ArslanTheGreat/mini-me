"""Pickaxe feel pass 113 round 12: movement files keep their exact bytes and parse-fault lines (TEST ONLY)."""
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
class PickaxeFeelPass113Round12Test(unittest.TestCase):
    def test_round_12_movement_guards(self):
        pre(self)
        hashes = {
            "projects/hidden-gems-beta/src/client/FootIK.luau": "0c682682f794cf5b",
            "projects/hidden-gems-beta/src/client/Locomotion.luau": "b9f6abc98334db40",
            "projects/hidden-gems-beta/src/client/PlayerMoves.luau": "dbf69d35df3a7d89",
            "projects/hidden-gems/Client/FootIK.luau": "0c682682f794cf5b",
            "projects/hidden-gems/Client/Locomotion.luau": "b9f6abc98334db40",
            "projects/hidden-gems/Client/PlayerMoves.luau": "517f61db34b368c5",
        }
        for rel, digest in hashes.items():
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:16], digest, rel)
        f = txt(BETA / "src/client/FootIK.luau").splitlines()
        self.assertEqual(f[225].strip(), "end")
        l = txt(BETA / "src/client/Locomotion.luau").splitlines()
        self.assertIn("if humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight", l[49])
        pm = txt(BETA / "src/client/PlayerMoves.luau").splitlines()
        self.assertEqual(pm[610].strip(), "end")
if __name__ == "__main__":
    unittest.main()
