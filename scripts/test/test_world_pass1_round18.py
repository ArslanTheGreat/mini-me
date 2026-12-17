"""World pass 1 round 18: FloorPatch must guard malformed Cards.finds results."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class FloorPatchCardsGuardTest(unittest.TestCase):
    def test_cards_finds_is_pcalled_and_shape_checked(self) -> None:
        src = read(BETA)
        self.assertIn("local function finiteCoordinate(value: any): boolean", src)
        self.assertIn('type(Cards) == "table" and type(Cards.finds) == "function"', src)
        self.assertIn("local listed, result = pcall(Cards.finds)", src)
        self.assertIn('listed and type(result) == "table"', src)
        self.assertIn('type(f) == "table" and typeof(f.pos) == "Vector3"', src)
        self.assertIn("finiteCoordinate(p.X)", src)
        self.assertIn("finiteCoordinate(p.Y)", src)
        self.assertIn("finiteCoordinate(p.Z)", src)
        self.assertNotIn("for _, f in ipairs(Cards.finds()) do", src)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
