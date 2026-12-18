"""Pickaxe feel pass 66 round 02: first seam chip hit colour tint (TEST ONLY)."""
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


class PickaxeFeelPass66Round02Test(unittest.TestCase):
    def test_round_02_chip_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipTint = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipTint = math.clamp(finiteNumber(CONFIG.firstSeamChipTint, 0.12), 0, 0.4)",
            "chipColour = chipColour:Lerp(colour, chipTint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipColour = if typeof(CONFIG.weakSpotColour)"), fn.index("local chipTint = math.clamp(finiteNumber(CONFIG.firstSeamChipTint, 0.12), 0, 0.4)"))
        self.assertLess(fn.index("chipColour = chipColour:Lerp(colour, chipTint)"), fn.index("local chipWhite"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
