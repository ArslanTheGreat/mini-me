"""Pickaxe feel pass 65 round 05: break shade beat floor (TEST ONLY)."""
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


class PickaxeFeelPass65Round05Test(unittest.TestCase):
    def test_round_05_break_shade_beat(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeBeat = 0.02,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local shadeBeat = math.clamp(finiteNumber(CONFIG.breakShadeBeat, 0.02), 0, 0.08)",
            "holdDelay = math.max(holdDelay, math.min(shadeBeat, seconds * 0.25))",
            "TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("hold = math.min(hold, shadeHoldMax)"), fn.index("local shadeBeat = math.clamp(finiteNumber(CONFIG.breakShadeBeat, 0.02), 0, 0.08)"))
        self.assertLess(fn.index("holdDelay = math.max(holdDelay, math.min(shadeBeat, seconds * 0.25))"), fn.index("TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)"))
        self.assertLess(0.20 + 0.02 + 0.05, 0.70)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
