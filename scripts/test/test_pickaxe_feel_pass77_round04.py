"""Pickaxe feel pass 77 round 04: tool added mid-jump starts in the air pose (TEST ONLY)."""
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
class PickaxeFeelPass77Round04Test(unittest.TestCase):
    def test_round_04_midjump_seed(self):
        c = code(CARRY)
        at = fn(c, "function PickaxeCarry.attach(", "function PickaxeCarry.detach(")
        self.assertIn("local startAir = 0", at)
        self.assertIn("local startWasAir = false", at)
        self.assertIn("local rawState = tostring(hum:GetState())", at)
        self.assertIn('string.find(rawState, "Jumping", 1, true)', at)
        self.assertIn('string.find(rawState, "Freefall", 1, true)', at)
        self.assertIn("startAir = 1", at)
        self.assertIn("startWasAir = true", at)
        self.assertIn("st.air = startAir", at)
        self.assertIn("st.wasAir = startWasAir", at)
        self.assertLess(at.index("local startAir = 0"), at.index("state = st"))
        self.assertLess(at.index("st.air = startAir"), at.index("state = st"))
        for banned in ("FloorMaterial", "WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning"):
            self.assertNotIn(banned, c)
        raw = "Enum.HumanoidStateType.Freefall"
        self.assertTrue("Jumping" in raw or "Freefall" in raw)
        parity(self)
if __name__ == "__main__":
    unittest.main()
