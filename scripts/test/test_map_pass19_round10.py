"""Pass 19 round 10: SeamWalk.clearance trusts nil or non-finite seam entries."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_clearance_skips_invalid_seams(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function SeamWalk.clearance("):source.index("-- The next point for a body")]
            self.assertIn('if type(seam) == "table" and finite(seam.x) and finite(seam.z) then', block)
            self.assertIn("local dx, dz = seam.x - x, seam.z - z", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
