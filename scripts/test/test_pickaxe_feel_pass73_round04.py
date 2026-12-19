"""Pickaxe feel pass 73 round 04: carry side keeps clear of the body (TEST ONLY)."""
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
class PickaxeFeelPass73Round04Test(unittest.TestCase):
    def test_round_04_carry_body_side_min(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.CARRY_BODY_SIDE_MIN = -0.06",
            "local carryBodySideMin = math.clamp(tonumber(PickaxeCarry.CARRY_BODY_SIDE_MIN) or -0.06, -0.12, 0)",
            "side = math.max(side, carryBodySideMin)",
        ):
            self.assertIn(s, c)
        ret = c.index("return { lift = lift, back = back")
        self.assertLess(c.index("side = math.clamp(side, -carrySideCap, carrySideCap)"), c.index("side = math.max(side, carryBodySideMin)"))
        self.assertLess(c.index("side = math.max(side, carryBodySideMin)"), ret)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
