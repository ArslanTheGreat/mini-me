"""Pickaxe feel pass 70 round 12: break sparks live longer and print (TEST ONLY)."""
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


class PickaxeFeelPass70Round12Test(unittest.TestCase):
    def test_round_12_break_spark_life(self) -> None:
        j = code(JUICE)
        self.assertIn("breakSparkLife = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local breakSparkLife = math.clamp(finiteNumber(CONFIG.breakSparkLife, 0.12), 0, 0.3)",
            "seconds = seconds * (1 + breakSparkLife)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local seconds = tonumber(CONFIG.sparkSeconds) or 0.38"), fn.index("local breakSparkLife = math.clamp(finiteNumber(CONFIG.breakSparkLife, 0.12), 0, 0.3)"))
        self.assertLess(fn.index("seconds = seconds * (1 + breakSparkLife)"), fn.index("local safeColour = if typeof(colour) == \"Color3\""))
        self.assertIn('print("[Juice] feel pass 70 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
