"""Pass 19 round 14: CreatureShells.start lets one bad model abort the whole scan and lock started."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CreatureShells.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_start_isolates_each_build(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function Shells.start()"):source.index('print(string.format("[Shells] %d creatures given a neck pivot"')]
            self.assertIn("local ok, moved = pcall(build, m, Vector3.new(0.5, 0.5, 0.5))", block)
            self.assertIn("if not ok then", block)
            self.assertIn("elseif moved then", block)
            self.assertIn("build failed:", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
