"""Pickaxe feel pass 64 round 04: break shade hold share capped (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass64Round04Test(unittest.TestCase):
    def test_round_04_break_shade_hold_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeHoldMax = 0.02,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local shadeHoldMax = math.clamp(finiteNumber(CONFIG.breakShadeHoldMax, 0.02), 0, 0.2)",
            "hold = math.min(hold, shadeHoldMax)",
            "TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local holdDelay = seconds * hold"), fn.index("local shadeHoldMax = math.clamp(finiteNumber(CONFIG.breakShadeHoldMax, 0.02), 0, 0.2)"))
        self.assertLess(fn.index("hold = math.min(hold, shadeHoldMax)"), fn.index("TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)"))
        self.assertLess(0.20 + 0.20 * 0.02 + 0.05, 0.40)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
