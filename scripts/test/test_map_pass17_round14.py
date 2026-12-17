"""Pass 17 round 14 (superseded by NPC pass 1): TownDresser adds no welded accent sash.

Pass 17 round 14 made the old welded sash non-touching. NPC pass 1 removes the welded sash,
held props, paint and facing loop completely: the classic R6 look is owned by People.luau.
This test keeps the path pair equal and asserts the welded part is gone from both.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TownDresser.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_no_welded_sash_or_prop_remains(self) -> None:
        for source in (self.beta, self.map):
            for gone in ("Accent sash", "sash.Parent = model", "WeldConstraint", "Instance.new(\"Weld\")",
                         "buildProp", "Transform ="):
                self.assertNotIn(gone, source, gone)
            self.assertIn("no welded parts added", source)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
