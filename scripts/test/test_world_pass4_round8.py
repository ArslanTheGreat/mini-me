"""World pass 4 round 8: BETA UndergroundLight must remember and hold its cave preset clock."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UndergroundLight.luau"


class UndergroundLightPresetTest(unittest.TestCase):
    def test_beta_tracks_active_preset_and_restores_clock(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertTrue("local activePreset = nil" in src, "beta needs activePreset storage")
        self.assertTrue("activePreset = preset" in src, "beta enter must store preset")
        self.assertTrue("activePreset = nil" in src[src.index("local function leave(name)"):], "beta leave must clear preset")
        hold = "if area and activePreset and math.abs(Lighting.ClockTime - activePreset.clock) > 0.01 then"
        self.assertTrue(hold in src, "beta needs preset clock hold")
        self.assertTrue("Lighting.ClockTime = activePreset.clock" in src, "beta hold must restore clock")

    def test_map_keeps_same_preset_hold(self) -> None:
        src = MAP.read_text(encoding="utf-8")
        self.assertTrue("local activePreset = nil" in src, "map activePreset stays")
        self.assertTrue("if area and activePreset and math.abs(Lighting.ClockTime - activePreset.clock) > 0.01 then" in src, "map hold stays")
        self.assertTrue("activePreset = preset" in src and "activePreset = nil" in src, "map set/clear stays")


if __name__ == "__main__":
    unittest.main()
