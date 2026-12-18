"""Pickaxe feel pass 64 round 06: weak spot hold share capped (TEST ONLY)."""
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


class PickaxeFeelPass64Round06Test(unittest.TestCase):
    def test_round_06_weak_spot_hold_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotHoldMax = 0.15,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local spotHoldMax = math.clamp(finiteNumber(CONFIG.weakSpotHoldMax, 0.15), 0, 0.5)",
            "hold = math.min(hold, spotHoldMax)",
            "TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local holdDelay = seconds * hold"), fn.index("local spotHoldMax = math.clamp(finiteNumber(CONFIG.weakSpotHoldMax, 0.15), 0, 0.5)"))
        self.assertLess(fn.index("hold = math.min(hold, spotHoldMax)"), fn.index("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
