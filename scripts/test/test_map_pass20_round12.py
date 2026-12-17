"""Pass 20 round 12: OreNodes.dress trusts pre-set Pick and Hits attributes, so NaN, infinity or zero poison a node."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "OreNodes.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "OreNodes.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_pick_and_hits_are_sanitized_after_defaults(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function validCount(value, fallback)", source)
            dress = source[source.index("function OreNodes.dress("):source.index("-- Adopt every map folder")]
            self.assertIn('if node:GetAttribute("Pick") == nil then', dress)
            self.assertIn('node:SetAttribute("Pick", math.max(1, math.floor(need)))', dress)
            self.assertIn('local safePick = validCount(pick, 1)', dress)
            self.assertIn("if safePick ~= pick then", dress)
            self.assertIn('node:SetAttribute("Pick", safePick)', dress)
            self.assertIn('if node:GetAttribute("Hits") == nil then', dress)
            self.assertIn('node:SetAttribute("Hits", Config.seamHits)', dress)
            self.assertIn("local safeHits = validCount(hits, validCount(Config.seamHits, 1))", dress)
            self.assertIn("if safeHits ~= hits then", dress)
            self.assertIn('node:SetAttribute("Hits", safeHits)', dress)
            self.assertLess(dress.index('if node:GetAttribute("Pick") == nil then'), dress.index("local safePick = validCount(pick, 1)"))
            self.assertLess(dress.index('if node:GetAttribute("Hits") == nil then'), dress.index("local safeHits = validCount(hits, validCount(Config.seamHits, 1))"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
