"""Pickaxe feel pass 70 round 11: break sparks warm white core (TEST ONLY)."""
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


class PickaxeFeelPass70Round11Test(unittest.TestCase):
    def test_round_11_break_spark_white(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkWhite = 0.08,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkWhite = math.clamp(finiteNumber(CONFIG.breakSparkWhite, 0.08), 0, 0.25)",
            "spark.Color = spark.Color:Lerp(Color3.fromRGB(255, 248, 232), breakSparkWhite)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("spark.Color = spark.Color:Lerp(hotColour, breakSparkHot)"), fn.index("local breakSparkWhite = math.clamp(finiteNumber(CONFIG.breakSparkWhite, 0.08), 0, 0.25)"))
        self.assertLess(fn.index("spark.Color = spark.Color:Lerp(Color3.fromRGB(255, 248, 232), breakSparkWhite)"), fn.index("spark.Transparency = 0"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
