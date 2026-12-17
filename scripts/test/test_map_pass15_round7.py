"""Pass 15 round 7: GirlUltimate.fire leaves a stale refusal reason when the character has no root."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlUltimate.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        cut = self.raw.index("function GirlUltimate.fire(")
        end = self.raw.index("function GirlUltimate.start()")
        self.fire = self.raw[cut:end]

    def test_no_character_sets_reason(self) -> None:
        fire = self.fire
        self.assertIn('player:SetAttribute("HG_UltReason", "no character")', fire)
        branch = fire[fire.index("if not root then"):fire.index('return false, "no character"')]
        self.assertIn('player:SetAttribute("HG_UltReason", "no character")', branch)

    def test_reason_is_set_before_return(self) -> None:
        fire = self.fire
        mark = 'player:SetAttribute("HG_UltReason", "no character")'
        self.assertIn(mark, fire)
        self.assertLess(fire.index("if not root then"), fire.index(mark))
        self.assertLess(fire.index(mark), fire.index('return false, "no character"'))

    def test_fire_simulation_refreshes_reason(self) -> None:
        self.assertIn('player:SetAttribute("HG_UltReason", "no character")', self.fire)
        attrs = {"HG_UltReason": "still charging"}

        def fire(ok: bool, root: bool) -> bool:
            if not ok:
                attrs["HG_UltReason"] = "still charging"
                return False
            if not root:
                attrs["HG_UltReason"] = "no character"
                return False
            attrs["HG_UltReason"] = None
            return True

        self.assertFalse(fire(True, False))
        self.assertEqual("no character", attrs["HG_UltReason"])
        self.assertTrue(fire(True, True))
        self.assertIsNone(attrs["HG_UltReason"])


if __name__ == "__main__":
    unittest.main()
