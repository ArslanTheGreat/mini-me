"""Pass 19 round 8: GirlUltimate.forceSeamMineStr trusts a raw Hits attribute into math.clamp."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlUltimate.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlUltimate.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_force_seam_mine_str_sanitizes_needed(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function forceSeamMineStr(seam, needed)"):source.index("local ROOT_KINDS")]
            self.assertIn("local n = tonumber(needed)", block)
            self.assertIn("n == nil or n ~= n or n == math.huge or n == -math.huge or n < 1", block)
            self.assertIn("needed = math.floor(n)", block)
            self.assertIn('seam:SetAttribute("MineStr", needed)', block)
            self.assertIn('seam:SetAttribute("DamageStage", stage)', block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
