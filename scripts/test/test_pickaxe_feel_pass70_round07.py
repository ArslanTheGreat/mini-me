"""Pickaxe feel pass 70 round 07: break sparks lift higher (TEST ONLY)."""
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


class PickaxeFeelPass70Round07Test(unittest.TestCase):
    def test_round_07_break_spark_up(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkUp = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkUp = math.clamp(finiteNumber(CONFIG.breakSparkUp, 0.12), 0, 0.3)",
            "up = math.clamp(up + breakSparkUp, 0.5, 1.7)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("up = math.clamp(up * Juice.hitStreakSparkUp(streak), 0.5, 1.6)"), fn.index("local breakSparkUp = math.clamp(finiteNumber(CONFIG.breakSparkUp, 0.12), 0, 0.3)"))
        self.assertLess(fn.index("up = math.clamp(up + breakSparkUp, 0.5, 1.7)"), fn.index("local spinDeg"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
