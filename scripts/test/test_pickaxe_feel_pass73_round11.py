"""Pickaxe feel pass 73 round 11: stronger impact frame and hit bar (TEST ONLY)."""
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
class PickaxeFeelPass73Round11Test(unittest.TestCase):
    def test_round_11_impact_frame_and_bar_pop(self) -> None:
        j = code(JUICE)
        for s in ("impactFramePop = 0.18,", "impactBarPop = 0.15,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        for s in (
            "local impactFramePop = math.clamp(finiteNumber(CONFIG.impactFramePop, 0.18), 0, 0.5)",
            "scale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)",
            "local impactBarPop = math.clamp(finiteNumber(CONFIG.impactBarPop, 0.15), 0, 0.5)",
            "barWidth = barWidth * (1 + impactBarPop)",
            "barHeight = barHeight * (1 + impactBarPop)",
        ):
            self.assertIn(s, fn)
        old_scale = "scale = math.clamp(scale * Juice.hitStreakScale(state.hitHeat), 0.75, 1.6)"
        self.assertLess(fn.index(old_scale), fn.index("local impactFramePop"))
        self.assertLess(fn.index("scale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)"), fn.index("state.impactToken += 1"))
        self.assertLess(fn.index("barHeight = barHeight * Juice.hitStreakBarHeight(state.hitHeat)"), fn.index("local impactBarPop"))
        self.assertLess(fn.index("barHeight = barHeight * (1 + impactBarPop)"), fn.index("local barSeconds"))
        self.assertLess(fn.index("barWidth = barWidth * (1 + impactBarPop)"), fn.index("impactBar.Size = UDim2.new(barWidth * scale"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
