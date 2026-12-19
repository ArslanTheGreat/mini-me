"""Pickaxe feel pass 67 round 05: first seam chip warm edge (TEST ONLY)."""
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


class PickaxeFeelPass67Round05Test(unittest.TestCase):
    def test_round_05_chip_edge(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipEdge = 0.04,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipEdge = math.clamp(finiteNumber(CONFIG.firstSeamChipEdge, 0.04), 0, 0.2)",
            "chipColour = chipColour:Lerp(Color3.fromRGB(255, 244, 226), chipEdge)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("chipColour = chipColour:Lerp(Color3.fromRGB(255, 255, 255), chipWhite)"), fn.index("local chipEdge = math.clamp(finiteNumber(CONFIG.firstSeamChipEdge, 0.04), 0, 0.2)"))
        self.assertLess(fn.index("chipColour = chipColour:Lerp(Color3.fromRGB(255, 244, 226), chipEdge)"), fn.index("local darkHint = math.clamp(finiteNumber(CONFIG.firstSeamChipDarkHint, 0.05), 0, 0.2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
