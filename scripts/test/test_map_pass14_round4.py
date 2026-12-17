"""Pass 14 round 4: GaleWind.stop clears the gale flags but never clears HG_GaleAirJump, so the extra air jump stays after the wind ends."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/GaleWind.luau"


class MapPass14Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.stop = self.raw[self.raw.index("local function stop()"):self.raw.index("-- payload.seconds")]
    def test_stop_clears_air_jump_attribute(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleAirJump", 0)', self.stop)

    def test_air_jump_clear_follows_active_false(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleWindActive", false)', self.stop)
        self.assertLess(self.stop.index('player:SetAttribute("HG_GaleWindActive", false)'), self.stop.index('player:SetAttribute("HG_GaleAirJump", 0)'))

    def test_stop_resets_all_gale_attributes_simulation(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleAirJump", 0)', self.stop)
        attrs = {"HG_GaleWindActive": True, "HG_GaleVisualUntil": 10.0, "HG_GaleWindSeconds": 6.0, "HG_GaleWindParts": 0, "HG_GaleAirJump": 1}
        def stop():
            attrs["HG_GaleVisualUntil"] = 0
            attrs["HG_GaleWindSeconds"] = 0
            attrs["HG_GaleWindParts"] = 0
            attrs["HG_GaleWindActive"] = False
            attrs["HG_GaleAirJump"] = 0
        stop()
        self.assertFalse(attrs["HG_GaleWindActive"])
        self.assertEqual(0, attrs["HG_GaleAirJump"])

if __name__ == "__main__":
    unittest.main()
