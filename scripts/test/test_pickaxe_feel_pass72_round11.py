"""Pickaxe feel pass 72 round 11: impact white bar and core (TEST ONLY)."""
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
class PickaxeFeelPass72Round11Test(unittest.TestCase):
    def test_round_11_impact_white(self) -> None:
        j = code(JUICE)
        for s in ("impactBarWhite = 0.50,", "impactStarWhite = 0.25,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function impactStar"):c.index("local function impactDust")]
        for s in (
            "local impactStarWhite = math.clamp(finiteNumber(CONFIG.impactStarWhite, 0.25), 0, 0.6)",
            "bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), impactStarWhite)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local starCore = math.clamp(finiteNumber(CONFIG.impactStarCore, 0.16), 0, 0.5)"), fn.index("local impactStarWhite"))
        self.assertLess(fn.index("bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), impactStarWhite)"), fn.index("local starTierTint"))
        full = c
        for s in (
            "local impactBarWhite = math.clamp(finiteNumber(CONFIG.impactBarWhite, 0.50), 0, 1)",
            "impactBar.BackgroundColor3 = impactBar.BackgroundColor3:Lerp(Color3.fromRGB(255, 255, 255), impactBarWhite)",
        ):
            self.assertIn(s, full)
        self.assertLess(full.index("impactBar.BackgroundColor3 = barColour:Lerp(hot, Juice.hitStreakTint(state.hitHeat))"), full.index("local impactBarWhite"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
