"""Pass 19 round 5: CastRigs multi-part tools leave the haft, pole and stick unwelded at the origin."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CastRigs.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_secondary_tool_parts_are_positioned_and_welded(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function buildTool(kind, handCF)"):source.index("local started = false")]
            self.assertIn("local extras = {}", block)
            self.assertIn('table.insert(extras, { part("Hammer haft"', block)
            self.assertIn('table.insert(extras, { part("Net pole"', block)
            self.assertIn('table.insert(extras, { part("Broom stick"', block)
            self.assertIn("p.CFrame = handCF * offset", block)
            self.assertIn("weld.Part0 = tool", block)
            self.assertIn("weld.Part1 = p", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
