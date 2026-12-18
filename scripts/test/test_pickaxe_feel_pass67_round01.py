"""Pickaxe feel pass 67 round 01: first seam chip block flake shape (TEST ONLY)."""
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


class PickaxeFeelPass67Round01Test(unittest.TestCase):
    def test_round_01_chip_block_shape(self) -> None:
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "part.Size = chipDims",
            "part.Shape = Enum.PartType.Block",
            "part.Shape = Enum.PartType.Ball",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("part.Size = chipDims"), fn.index("part.Shape = Enum.PartType.Block"))
        self.assertLess(fn.index("if count < needHits then"), fn.index("part.Shape = Enum.PartType.Block"))
        self.assertLess(fn.index("part.Shape = Enum.PartType.Block"), fn.index("part.Shape = Enum.PartType.Ball"))
        self.assertLess(fn.index("part.Shape = Enum.PartType.Ball"), fn.index("if type(CONFIG.weakSpotSeconds)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
