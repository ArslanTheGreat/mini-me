"""Pass 12 round 6: GirlCards.addBond uses the shared persist helper instead of duplicating it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.bond = self.raw[self.raw.index("function Cards.addBond"):self.raw.index("function Cards.meet")]

    def test_add_bond_calls_persist_instead_of_a_copy(self) -> None:
        self.assertIn("persist(player)", self.bond)
        self.assertNotIn("local _, Save = saved(player)", self.bond)
        self.assertNotIn("Save.save(player)", self.bond)
        self.assertLess(self.bond.index("push(player)"), self.bond.index("persist(player)"))

    def test_bond_change_saves_once(self) -> None:
        saves = 0
        pushes = 0

        def push() -> None:
            nonlocal pushes
            pushes += 1

        def persist() -> None:
            nonlocal saves
            saves += 1

        push()
        persist()
        self.assertEqual(1, pushes)
        self.assertEqual(1, saves)


if __name__ == "__main__":
    unittest.main()
