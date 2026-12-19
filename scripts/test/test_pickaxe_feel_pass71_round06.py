"""Pickaxe feel pass 71 round 06: cap break spark life (TEST ONLY)."""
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


class PickaxeFeelPass71Round06Test(unittest.TestCase):
    def test_round_06_break_spark_life_max(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkLifeMax = 0.45,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkLifeMax = math.clamp(finiteNumber(CONFIG.breakSparkLifeMax, 0.45), 0.2, 0.7)",
            "seconds = math.min(seconds, breakSparkLifeMax)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("seconds = seconds * (1 + breakSparkLife)"), fn.index("local breakSparkLifeMax = math.clamp(finiteNumber(CONFIG.breakSparkLifeMax, 0.45), 0.2, 0.7)"))
        self.assertLess(fn.index("seconds = math.min(seconds, breakSparkLifeMax)"), fn.index("local safeColour = if typeof(colour) == \"Color3\""))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
