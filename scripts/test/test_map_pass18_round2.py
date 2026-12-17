"""Pass 18 round 2: VaultDress pack stones collide across the vault landing route."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.beta_pack = self.beta[self.beta.index("-- pack walls against the rock"):self.beta.index("-- timber props")]
        self.map_pack = self.map[self.map.index("-- pack walls against the rock"):self.map.index("-- timber props")]

    def test_pack_stones_are_noncolliding(self) -> None:
        for block in (self.beta_pack, self.map_pack):
            self.assertIn('part("Pack stone"', block)
            self.assertNotIn("M.Slate, true)", block)
            self.assertGreaterEqual(block.count("M.Slate, false)"), 2)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
