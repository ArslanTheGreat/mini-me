"""Pickaxe feel pass 71 round 05: cap break spark hot (TEST ONLY)."""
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


class PickaxeFeelPass71Round05Test(unittest.TestCase):
    def test_round_05_break_spark_hot_max(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkHotMax = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkHotMax = math.clamp(finiteNumber(CONFIG.breakSparkHotMax, 0.12), 0, 0.3)",
            "breakSparkHot = math.min(breakSparkHot, breakSparkHotMax)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local breakSparkHot = math.clamp(finiteNumber(CONFIG.breakSparkHot, 0.10), 0, 0.3)"), fn.index("local breakSparkHotMax = math.clamp(finiteNumber(CONFIG.breakSparkHotMax, 0.12), 0, 0.3)"))
        self.assertLess(fn.index("breakSparkHot = math.min(breakSparkHot, breakSparkHotMax)"), fn.index("spark.Color = spark.Color:Lerp(hotColour, breakSparkHot)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
