"""Pickaxe feel pass 86 round 10: GUI rebuild is pcall guarded and fails quietly without PlayerGui (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round10Test(unittest.TestCase):
    def test_round_10_rebuild_fails_quiet(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("local ok = pcall(function()", build)
        self.assertIn("if playerGui == nil then", build)
        self.assertIn('error("no playerGui")', build)
        self.assertIn("return ok", build)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("local aliveOk, alive = pcall(function()", gr)
        self.assertIn("if not buildJuiceGui() then", gr)
        self.assertIn("return false", gr)
        def build_model(has_gui):
            try:
                if not has_gui:
                    raise RuntimeError("no playerGui")
                return True
            except Exception:
                return False
        self.assertFalse(build_model(False))
        self.assertTrue(build_model(True))
        parity(self)
if __name__ == "__main__":
    unittest.main()
