"""Pickaxe feel pass 65 round 08: weak spot beat floor (TEST ONLY)."""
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


class PickaxeFeelPass65Round08Test(unittest.TestCase):
    def test_round_08_weak_spot_beat_min(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotBeatMin = 0.03,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local spotBeat = math.clamp(finiteNumber(CONFIG.weakSpotBeatMin, 0.03), 0, 0.1)",
            "holdDelay = math.max(holdDelay, math.min(spotBeat, math.max(0, spotMaxLife - seconds - gapMargin)))",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local gapMargin = math.clamp(finiteNumber(CONFIG.weakSpotGapMargin, 0.03), 0, 0.15)"), fn.index("local spotBeat = math.clamp(finiteNumber(CONFIG.weakSpotBeatMin, 0.03), 0, 0.1)"))
        self.assertLess(fn.index("holdDelay = math.max(holdDelay, math.min(spotBeat, math.max(0, spotMaxLife - seconds - gapMargin)))"), fn.index("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
