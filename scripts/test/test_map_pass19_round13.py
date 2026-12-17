"""Pass 19 round 13: CreatureSkin keeps destroyed crests in the Heartbeat list forever."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureSkin.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CreatureSkin.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_heartbeat_prunes_dead_crests(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("RunService.Heartbeat:Connect(function()"):source.index('print(string.format("[Creature] %d crests moving')]
            self.assertIn("for index = #crests, 1, -1 do", block)
            self.assertIn("if c.weld and c.weld.Parent then", block)
            self.assertIn("table.remove(crests, index)", block)
            self.assertLess(block.index("c.light.Brightness ="), block.index("table.remove(crests, index)"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
