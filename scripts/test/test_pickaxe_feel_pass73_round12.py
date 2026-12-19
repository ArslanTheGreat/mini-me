"""Pickaxe feel pass 73 round 12: longer impact hold and Ready print (TEST ONLY)."""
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
class PickaxeFeelPass73Round12Test(unittest.TestCase):
    def test_round_12_impact_hold_add(self) -> None:
        j = code(JUICE)
        self.assertIn("impactHoldAdd = 0.015,", j)
        c = code(CLIENT)
        fn = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local impactHoldAdd = math.clamp(finiteNumber(CONFIG.impactHoldAdd, 0.015), 0, 0.06)",
            "starHold = starHold + impactHoldAdd",
            "if starHold > 0 then",
            "task.delay(starHold, function()",
            "task.delay(seconds + 0.05 + starHold, function()",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local starHold = impactStarHold"), fn.index("local impactHoldAdd"))
        self.assertLess(fn.index("starHold = starHold + impactHoldAdd"), fn.index("local starTilt"))
        self.assertIn('print("[Juice] feel pass 73 ready:', c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
