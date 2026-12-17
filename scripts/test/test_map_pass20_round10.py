"""Pass 20 round 10: TownDresser leaves hammer and broom heads out of props, so only the shaft swings."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TownDresser.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass20Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_secondary_heads_join_the_motion_list(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local extra = nil", source)
            self.assertIn('local _, headWeld = weldPart(hand, "Hammer head"', source)
            self.assertIn('local _, headWeld = weldPart(hand, "Broom head"', source)
            self.assertEqual(source.count("extra = headWeld"), 2)
            self.assertIn("if extra then", source)
            self.assertIn("weld = extra, base = extra.C0, kind = kind, phase = phase", source)
            self.assertGreater(source.index("if extra then"), source.index("local phase = math.random() * 6.28"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
