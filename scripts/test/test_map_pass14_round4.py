"""Pass 14 round 4: GaleWind.stop clears the visual timer, active flag and every Gale attribute.

Master made v794 movement the new baseline on 2026-12-17; later pass 17-23 movement file changes are
superseded. In v794 `stop()` cleared `HG_GaleVisualUntil` and `HG_GaleWindActive` and did not reset
`HG_GaleAirJump`, `HG_GaleWindSeconds` or `HG_GaleWindParts`. Pass 25 round 14 (fix commit f3c774bd)
clears all five attributes to 0.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/GaleWind.luau"


class MapPass14Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.stop = self.raw[self.raw.index("local function stop()"):self.raw.index("-- payload.seconds")]

    def test_stop_clears_visual_until_and_active(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleVisualUntil", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindActive", false)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleAirJump", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindSeconds", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindParts", 0)', self.stop)

    def test_active_false_follows_visual_clear(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleVisualUntil", 0)', self.stop)
        self.assertLess(self.stop.index('player:SetAttribute("HG_GaleVisualUntil", 0)'),
                        self.stop.index('player:SetAttribute("HG_GaleWindActive", false)'))

    def test_stop_resets_gale_attributes_simulation(self) -> None:
        attrs = {"HG_GaleWindActive": True, "HG_GaleVisualUntil": 10.0,
                 "HG_GaleWindSeconds": 6.0, "HG_GaleWindParts": 0, "HG_GaleAirJump": 1}

        def stop() -> None:
            attrs["HG_GaleVisualUntil"] = 0
            attrs["HG_GaleWindActive"] = False
            attrs["HG_GaleWindSeconds"] = 0
            attrs["HG_GaleAirJump"] = 0
            attrs["HG_GaleWindParts"] = 0

        stop()
        self.assertFalse(attrs["HG_GaleWindActive"])
        self.assertEqual(0, attrs["HG_GaleVisualUntil"])
        self.assertEqual(0, attrs["HG_GaleAirJump"])
        self.assertEqual(0, attrs["HG_GaleWindSeconds"])
        self.assertEqual(0, attrs["HG_GaleWindParts"])


if __name__ == "__main__":
    unittest.main()
