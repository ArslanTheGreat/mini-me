"""Pickaxe feel pass 78 round 11: look reset and release forget the last swing frame (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass78Round11Test(unittest.TestCase):
    def test_round_11_last_swing_frame(self):
        cl = code(CLIENT)
        look = fn(cl, "local function clearLook()", "local function pickNow()")
        rel = fn(cl, "local function releaseTool()", "local function watchCharacter")
        self.assertIn("state.lastSwingFrame = nil", look)
        self.assertIn("state.lastSwingFrame = nil", rel)
        self.assertLess(look.index("state.swingSlashDone = false"), look.index("state.lastSwingFrame = nil"))
        self.assertLess(rel.index("state.swingSlashDone = false"), rel.index("state.lastSwingFrame = nil"))
        self.assertLess(rel.index("state.lastSwingFrame = nil"), rel.index("state.lastComboPhase = nil"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
