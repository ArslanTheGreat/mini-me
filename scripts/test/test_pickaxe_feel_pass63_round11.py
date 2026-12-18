"""Pickaxe feel pass 63 round 11: break shade holds before it collapses (TEST ONLY)."""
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


class PickaxeFeelPass63Round11Test(unittest.TestCase):
    def test_round_11_break_shade_hold(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeHold = 0.15,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local hold = math.clamp(finiteNumber(CONFIG.breakShadeHold, 0.15), 0, 0.5)",
            "local holdDelay = seconds * hold",
            "TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)",
            "task.delay(heightSeconds + holdDelay, function()",
            "task.delay(seconds + holdDelay + 0.05, function()",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local holdDelay = seconds * hold"), fn.index("TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)"))
        self.assertLess(fn.index("TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay)"), fn.index("task.delay(heightSeconds + holdDelay, function()"))
        self.assertLess(fn.index("task.delay(heightSeconds + holdDelay, function()"), fn.index("task.delay(seconds + holdDelay + 0.05, function()"))
        self.assertNotIn("task.delay(heightSeconds, function()", fn)
        self.assertNotIn("task.delay(seconds + 0.05, function()", fn)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
