"""Pickaxe feel pass 113 round 13: protected files stay byte-identical and no pass 113 marker enters source (TEST ONLY)."""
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
class PickaxeFeelPass113Round13Test(unittest.TestCase):
    def test_round_13_protected_guards(self):
        pre(self)
        self.assertEqual(hashlib.sha256((BETA / "src/shared/Pickaxe.luau").read_bytes()).hexdigest()[:16], "153f021c0278137f")
        self.assertEqual(hashlib.sha256((BETA / "src/shared/Tools.luau").read_bytes()).hexdigest()[:16], "9fd4a447163c380d")
        self.assertEqual(hashlib.sha256((BETA / "src/shared/PickaxeJuice.luau").read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256((BETA / "src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256((BETA / "src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        hud = json.loads(txt(ROOT / "docs/HUD-READONLY-HASHES.json"))["files"]
        for rel, digest in hud.items():
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest(), digest, rel)
        hits = [str(p.relative_to(ROOT)) for base in (BETA, MAP) for p in base.rglob("*.luau") if "PASS_113" in txt(p) or "pass113" in txt(p)]
        self.assertEqual(hits, [])
if __name__ == "__main__":
    unittest.main()
