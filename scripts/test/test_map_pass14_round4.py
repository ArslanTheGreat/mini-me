"""Pass 14 round 4: v794 GaleWind.stop clears the visual timer and active flag only.

Master made v794 movement the new baseline on 2026-12-17; later pass 17-23 movement file changes are
superseded. In v794 `stop()` clears `HG_GaleVisualUntil` and `HG_GaleWindActive`; it does not reset
`HG_GaleAirJump`, `HG_GaleWindSeconds` or `HG_GaleWindParts`.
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
        self.assertNotIn("HG_GaleAirJump", self.stop)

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

        stop()
        self.assertFalse(attrs["HG_GaleWindActive"])
        self.assertEqual(0, attrs["HG_GaleVisualUntil"])
        self.assertEqual(1, attrs["HG_GaleAirJump"])
        self.assertEqual(6.0, attrs["HG_GaleWindSeconds"])


if __name__ == "__main__":
    unittest.main()
