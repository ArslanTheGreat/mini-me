"""Pickaxe feel pass 70 round 08: break sparks reach wider (TEST ONLY)."""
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


class PickaxeFeelPass70Round08Test(unittest.TestCase):
    def test_round_08_break_spark_reach(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkReach = 0.30,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkReach = math.clamp(finiteNumber(CONFIG.breakSparkReach, 0.30), 0, 0.5)",
            "reach = math.clamp(reach * (1 + breakSparkReach), 0, 6)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local reach = Juice.hitStreakReach(streak, finiteNumber(CONFIG.sparkReach, 2.4))"), fn.index("local breakSparkReach = math.clamp(finiteNumber(CONFIG.breakSparkReach, 0.30), 0, 0.5)"))
        self.assertLess(fn.index("reach = math.clamp(reach * (1 + breakSparkReach), 0, 6)"), fn.index("local endPos = at + dir * reach"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
