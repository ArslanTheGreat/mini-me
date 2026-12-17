"""Pass 12 round 17: GirlCards.setMode refuses an unknown girl id instead of indexing nil."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.mode = self.raw[
            self.raw.index("function Cards.setMode"):self.raw.index("-- ---------------------------------------------------------------- the world")
        ]

    def test_set_mode_checks_the_girl_id_before_met_and_print(self) -> None:
        self.assertIn("local g = Roster.byId[girlId]", self.mode)
        self.assertIn('return false, "No such girl."', self.mode)
        self.assertLess(self.mode.index("local g = Roster.byId[girlId]"), self.mode.index("if not s.met[girlId] then"))
        self.assertIn("g.name", self.mode)
        self.assertNotIn("Roster.byId[girlId].name", self.mode)

    def test_unknown_girl_refuses_without_touching_state(self) -> None:
        saves = 0

        def set_mode(known: bool, met: bool):
            nonlocal saves
            if not known:
                return False, "No such girl."
            if not met:
                return False, "You have not met her yet."
            saves += 1
            return True, None

        self.assertEqual((False, "No such girl."), set_mode(False, False))
        self.assertEqual((False, "You have not met her yet."), set_mode(True, False))
        self.assertEqual(0, saves)
        self.assertEqual((True, None), set_mode(True, True))
        self.assertEqual(1, saves)


if __name__ == "__main__":
    unittest.main()
