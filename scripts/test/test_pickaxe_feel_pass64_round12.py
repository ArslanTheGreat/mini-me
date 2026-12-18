"""Pickaxe feel pass 64 round 12: weak spot total life capped (TEST ONLY)."""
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


class PickaxeFeelPass64Round12Test(unittest.TestCase):
    def test_round_12_weak_spot_life_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotMaxLife = 0.62,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local spotMaxLife = math.clamp(finiteNumber(CONFIG.weakSpotMaxLife, 0.62), 0.2, 1.2)",
            "holdDelay = math.min(holdDelay, math.max(0, spotMaxLife - seconds))",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("hold = math.min(hold, spotHoldMax)"), fn.index("local spotMaxLife = math.clamp(finiteNumber(CONFIG.weakSpotMaxLife, 0.62), 0.2, 1.2)"))
        self.assertLess(fn.index("holdDelay = math.min(holdDelay, math.max(0, spotMaxLife - seconds))"), fn.index("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)"))
        self.assertLess(0.55 + (0.62 - 0.55) + 0.05, 0.70)
        self.assertIn('print("[Juice] feel pass 64 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
