"""Pickaxe feel pass 72 round 04: carry offsets capped and print (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass72Round04Test(unittest.TestCase):
    def test_round_04_carry_caps(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.CARRY_SIDE_CAP = 0.12",
            "PickaxeCarry.CARRY_BACK_CAP = 0.12",
            "side = math.clamp(side, -carrySideCap, carrySideCap)",
            "back = math.clamp(back, -carryBackCap, carryBackCap)",
        ):
            self.assertIn(s, c)
        ret = c.index("return { lift = lift, back = back")
        self.assertLess(c.index("local carrySideCap"), c.index("side = math.clamp(side, -carrySideCap, carrySideCap)"))
        self.assertLess(c.index("side = math.clamp(side, -carrySideCap, carrySideCap)"), ret)
        self.assertLess(c.index("back = math.clamp(back, -carryBackCap, carryBackCap)"), ret)
        self.assertIn('print("[Carry] feel pass 72 ready:', c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
