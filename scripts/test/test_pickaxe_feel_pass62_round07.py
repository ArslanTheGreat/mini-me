"""Pickaxe feel pass 62 round 07: weak spot holds before fading (TEST ONLY)."""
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


class PickaxeFeelPass62Round07Test(unittest.TestCase):
    def test_round_07_weak_spot_hold(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotHold = 0.18,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local hold = math.clamp(finiteNumber(CONFIG.weakSpotHold, 0.18), 0, 0.5)",
            "local holdDelay = seconds * hold",
            "TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)",
            "task.delay(seconds + holdDelay + 0.05, function()",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local holdDelay = seconds * hold"), fn.index("slot.tween = TweenService:Create(part, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)"))
        self.assertNotIn("task.delay(seconds + 0.05, function()", fn)
        self.assertLess(fn.index("slot.tween:Play()"), fn.index("task.delay(seconds + holdDelay + 0.05, function()"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
