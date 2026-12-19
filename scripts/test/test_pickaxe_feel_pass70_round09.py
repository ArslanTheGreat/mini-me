"""Pickaxe feel pass 70 round 09: break sparks bigger (TEST ONLY)."""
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


class PickaxeFeelPass70Round09Test(unittest.TestCase):
    def test_round_09_break_spark_size(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkSize = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkSize = math.clamp(finiteNumber(CONFIG.breakSparkSize, 0.12), 0, 0.35)",
            "scale = scale * (1 + breakSparkSize)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("scale = scale * Juice.hitStreakSize(streak)"), fn.index("local breakSparkSize = math.clamp(finiteNumber(CONFIG.breakSparkSize, 0.12), 0, 0.35)"))
        self.assertLess(fn.index("scale = scale * (1 + breakSparkSize)"), fn.index("spark.Size = Vector3.new(0.07 * scale, 0.07 * scale, 0.42 * scale)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
