"""Pass 18 round 1: GirlCompanions floating card is on by default and overlaps the HUD."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_cards_default_off_but_b_still_toggles(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local cardsOn = false", source)
            self.assertIn("Enum.KeyCode.B", source)
            self.assertIn("cardsOn = not cardsOn", source)
            self.assertIn("c.gui.Enabled = cardsOn", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
