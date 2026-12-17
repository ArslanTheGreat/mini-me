"""Pass 19 round 5 (updated by NPC pass 2): retired CastRigs carries no tool parts or welds."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CastRigs.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_retired_builder_has_no_secondary_tool_parts(self) -> None:
        for source in (self.beta, self.map):
            for gone in ("buildTool", "local extras = {}", "Hammer haft", "Net pole",
                         "Broom stick", "p.CFrame = handCF * offset", "weld.Part0 = tool"):
                self.assertNotIn(gone, source, gone)
            self.assertIn("[Cast] 0 rigs built: stock R6 folk carry no welded tools", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
