"""Pass 19 round 9: MineLife.swingGap trusts a NaN or infinite BETA_Pick into the gap table index."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "MineLife.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_swing_gap_sanitizes_pick(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function swingGap(player: Player): number"):source.index("local swingWired = nil")]
            self.assertIn('player:GetAttribute("BETA_Pick")', block)
            self.assertIn("if pick ~= pick or pick == math.huge or pick == -math.huge then", block)
            self.assertIn("pick = 1", block)
            self.assertIn("local pickIndex = math.clamp(math.floor(pick), 1, #gaps)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
