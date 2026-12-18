"""Pickaxe feel pass 66 round 03: first seam chip white core (TEST ONLY)."""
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


class PickaxeFeelPass66Round03Test(unittest.TestCase):
    def test_round_03_chip_white(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipWhite = 0.30,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipWhite = math.clamp(finiteNumber(CONFIG.firstSeamChipWhite, 0.30), 0, 0.6)",
            "chipColour = chipColour:Lerp(Color3.fromRGB(255, 255, 255), chipWhite)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("chipColour = chipColour:Lerp(colour, chipTint)"), fn.index("local chipWhite = math.clamp(finiteNumber(CONFIG.firstSeamChipWhite, 0.30), 0, 0.6)"))
        self.assertLess(fn.index("chipColour = chipColour:Lerp(Color3.fromRGB(255, 255, 255), chipWhite)"), fn.index("local chipGrow"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
