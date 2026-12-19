"""Pickaxe feel pass 70 round 10: break sparks warmer (TEST ONLY)."""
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


class PickaxeFeelPass70Round10Test(unittest.TestCase):
    def test_round_10_break_spark_hot(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkHot = 0.10,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkHot = math.clamp(finiteNumber(CONFIG.breakSparkHot, 0.10), 0, 0.3)",
            "spark.Color = spark.Color:Lerp(hotColour, breakSparkHot)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spark.Color = safeColour:Lerp(hotColour, heat)"), fn.index("local breakSparkHot = math.clamp(finiteNumber(CONFIG.breakSparkHot, 0.10), 0, 0.3)"))
        self.assertLess(fn.index("spark.Color = spark.Color:Lerp(hotColour, breakSparkHot)"), fn.index("spark.Transparency = 0"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
