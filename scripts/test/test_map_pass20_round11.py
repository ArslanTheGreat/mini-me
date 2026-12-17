"""Pass 20 round 11: FloorPatch trusts Cards.finds() to return a table of entries with Vector3 positions."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_finds_and_positions_are_guarded(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('if ok and type(Cards) == "table" and type(Cards.finds) == "function" then', source)
            self.assertIn("local okFinds, listed = pcall(Cards.finds)", source)
            self.assertIn('if okFinds and type(listed) == "table" then', source)
            self.assertIn("for _, f in ipairs(found) do", source)
            self.assertIn('if type(f) == "table" and typeof(f.pos) == "Vector3"', source)
            self.assertIn("and f.pos.X == f.pos.X and f.pos.Y == f.pos.Y and f.pos.Z == f.pos.Z", source)
            self.assertIn("and math.abs(f.pos.X) ~= math.huge and math.abs(f.pos.Y) ~= math.huge and math.abs(f.pos.Z) ~= math.huge then", source)
            self.assertNotIn("for _, f in ipairs(Cards.finds()) do", source)
            self.assertIn("started = true", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
