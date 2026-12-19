"""Pickaxe feel pass 69 round 03: caps chip grow (TEST ONLY)."""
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


class PickaxeFeelPass69Round03Test(unittest.TestCase):
    def test_round_03_chip_grow_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipGrowCap = 1.7,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipGrowCap = math.clamp(finiteNumber(CONFIG.firstSeamChipGrowCap, 1.7), 1, 2.2)",
            "chipGrow = math.min(chipGrow, chipGrowCap)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipGrow = math.clamp(finiteNumber(CONFIG.firstSeamChipGrow, 1.55), 1, 2.2)"), fn.index("local chipGrowCap = math.clamp(finiteNumber(CONFIG.firstSeamChipGrowCap, 1.7), 1, 2.2)"))
        self.assertLess(fn.index("chipGrow = math.min(chipGrow, chipGrowCap)"), fn.index("TweenService:Create(part, TweenInfo.new(chipSeconds"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
