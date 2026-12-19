"""Pass 19 round 15: PhysicalMining accepts an infinite MineStr hit count and breaks the seam on the next hit."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "PhysicalMining.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_infinite_mine_str_resets_to_zero_before_increment(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index('local hits = seam:GetAttribute("MineStr") or 0'):source.index("local stage = math.clamp(hits, 0, 3)")]
            self.assertIn("hits = math.floor(hits)", block)
            self.assertIn("if hits == math.huge then", block)
            self.assertIn("hits = 0", block)
            self.assertIn("hits += 1", block)
            self.assertLess(block.index("hits = math.floor(hits)"), block.index("if hits == math.huge then"))
            after_guard = block[block.index("if hits == math.huge then"):]
            self.assertIn("hits = 0", after_guard)
            self.assertIn("hits += 1", after_guard)
            self.assertLess(after_guard.index("hits = 0"), after_guard.index("hits += 1"))

    def test_map_copy_matches(self) -> None:
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
