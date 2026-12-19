"""Pickaxe feel pass 72 round 12: impact short hit stop and print (TEST ONLY)."""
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
class PickaxeFeelPass72Round12Test(unittest.TestCase):
    def test_round_12_impact_hold(self) -> None:
        j = code(JUICE)
        self.assertIn("impactStarHold = 0.045,", j)
        c = code(CLIENT)
        fn = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local impactStarHold = math.clamp(finiteNumber(CONFIG.impactStarHold, 0.045), 0, 0.12)",
            "if starHold > 0 then",
            "task.delay(starHold, function()",
            "task.delay(seconds + 0.05 + starHold, function()",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local impactStarHold"), fn.index("local angle = if i % 2 == 0 then 90 else 0"))
        self.assertLess(fn.index("task.delay(seconds + 0.05 + starHold, function()"), len(fn))
        self.assertIn('print("[Juice] feel pass 72 ready:', c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
