"""Pass 14 round 13: GirlUltimate.fire never clears HG_UltReason after a successful fire, leaving an old refusal reason on the player."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlUltimate.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.fire = self.raw[self.raw.index("function GirlUltimate.fire("):self.raw.index("function GirlUltimate.start()")]
    def test_success_clears_reason_attribute(self) -> None:
        self.assertIn('player:SetAttribute("HG_UltReason", nil)', self.fire)

    def test_reason_cleared_after_apply_before_charge_reset(self) -> None:
        self.assertLess(self.fire.index("GirlUltimate.apply(player, family, root.Position)"), self.fire.index('player:SetAttribute("HG_UltReason", nil)'))
        self.assertLess(self.fire.index('player:SetAttribute("HG_UltReason", nil)'), self.fire.index("s.charge = 0"))

    def test_reason_simulation(self) -> None:
        self.assertIn('player:SetAttribute("HG_UltReason", nil)', self.fire)
        attrs = {"HG_UltReason": "not charged"}
        def fire(ok):
            if not ok:
                attrs["HG_UltReason"] = "not charged"
                return False
            attrs["HG_UltReason"] = None
            return True
        self.assertFalse(fire(False))
        self.assertEqual("not charged", attrs["HG_UltReason"])
        self.assertTrue(fire(True))
        self.assertIsNone(attrs["HG_UltReason"])

if __name__ == "__main__":
    unittest.main()
