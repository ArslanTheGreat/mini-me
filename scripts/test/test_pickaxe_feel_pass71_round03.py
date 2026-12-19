"""Pickaxe feel pass 71 round 03: cap break spark reach (TEST ONLY)."""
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


class PickaxeFeelPass71Round03Test(unittest.TestCase):
    def test_round_03_break_spark_reach_max(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkReachMax = 0.35,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkReachMax = math.clamp(finiteNumber(CONFIG.breakSparkReachMax, 0.35), 0, 0.5)",
            "breakSparkReach = math.min(breakSparkReach, breakSparkReachMax)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local breakSparkReach = math.clamp(finiteNumber(CONFIG.breakSparkReach, 0.30), 0, 0.5)"), fn.index("local breakSparkReachMax = math.clamp(finiteNumber(CONFIG.breakSparkReachMax, 0.35), 0, 0.5)"))
        self.assertLess(fn.index("breakSparkReach = math.min(breakSparkReach, breakSparkReachMax)"), fn.index("reach = math.clamp(reach * (1 + breakSparkReach), 0, 6)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
