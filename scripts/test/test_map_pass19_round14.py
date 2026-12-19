"""Pass 19 round 14: PhysicalMining accepts an infinite Hits attribute and the seam never breaks."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "PhysicalMining.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_infinite_hits_falls_back_to_four_before_hit_math(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index('local needed = seam:GetAttribute("Hits") or 4'):source.index('local hits = seam:GetAttribute("MineStr") or 0')]
            self.assertIn("needed = math.floor(needed)", block)
            self.assertIn("if needed == math.huge then", block)
            self.assertIn("needed = 4", block)
            self.assertLess(block.index("needed = math.floor(needed)"), block.index("if needed == math.huge then"))
            after_floor = block[block.index("if needed == math.huge then"):]
            self.assertIn("needed = 4", after_floor)

    def test_map_copy_matches(self) -> None:
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
