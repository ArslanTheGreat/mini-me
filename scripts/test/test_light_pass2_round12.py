"""Pass 2 round 12: WorldMotion kept white anchor parts and bright mist/smoke particle colours.

Fresh fault (topic 4): the client WorldMotion module coloured its invisible spray, sound and smoke
anchor parts 255,255,255 (luma 1.00) and its Spray / Smoke emitters 190,205,215 and 214,214,220,
so any pass that reads part colours or particle tints saw near-white mist and white anchors. The
anchors go to a dark neutral and the puff colours come down to muted mist tones.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

MOTION = h.BETA / "client" / "WorldMotion.luau"
MOTION_MAP = h.MAP / "Client" / "WorldMotion.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class WorldMotionAirTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(MOTION)

    def test_anchor_parts_are_not_white(self) -> None:
        anchors = re.findall(r'part\((?:water|FX), (?:name|"WaterSound"|"SmokeAnchor"), Vector3\.new\(1, 1, 1\)[^\n]*Color3\.fromRGB\((\d+), (\d+), (\d+)\)', self.src)
        self.assertGreaterEqual(len(anchors), 3, "the spray, sound and smoke anchors must all be found")
        for rgb in anchors:
            colour = tuple(int(x) for x in rgb)
            self.assertLessEqual(h.luma(colour), 0.40, f"anchor part {colour} luma {h.luma(colour):.2f} is still pale")
        self.assertNotIn('"SmokeAnchor", Vector3.new(1, 1, 1), c.CFrame * CFrame.new(0, c.Size.Y / 2 + 1, 0), Color3.fromRGB(255, 255, 255)', self.src)

    def test_spray_and_smoke_colours_are_muted(self) -> None:
        spray = re.search(r"emitter\.Color = ColorSequence\.new\(Color3\.fromRGB\((\d+), (\d+), (\d+)\)\)\s*\n\s*emitter\.LightEmission = 0\.15", self.src)
        self.assertIsNotNone(spray, "the waterfall Spray emitter colour is missing")
        assert spray is not None
        spray_rgb = tuple(int(x) for x in spray.groups())
        self.assertLessEqual(h.luma(spray_rgb), 0.66, f"Spray colour {spray_rgb} luma {h.luma(spray_rgb):.2f} is near white")
        self.assertGreaterEqual(h.luma(spray_rgb), 0.40, f"Spray colour {spray_rgb} is too dark for mist")
        smoke = re.search(r'emitter\.Name = "Smoke".*?emitter\.Color = ColorSequence\.new\(Color3\.fromRGB\((\d+), (\d+), (\d+)\)\)', self.src, re.S)
        self.assertIsNotNone(smoke, "the Smoke emitter colour is missing")
        assert smoke is not None
        smoke_rgb = tuple(int(x) for x in smoke.groups())
        self.assertLessEqual(h.luma(smoke_rgb), 0.70, f"Smoke colour {smoke_rgb} luma {h.luma(smoke_rgb):.2f} is near white")
        self.assertGreaterEqual(h.luma(smoke_rgb), 0.40, f"Smoke colour {smoke_rgb} is too dark")

    def test_water_and_forge_stay(self) -> None:
        self.assertIn("Color3.fromRGB(130, 155, 170)", self.src, "the muted water colour changed")
        self.assertIn("light.Brightness = 1.2", self.src, "the forge light changed")

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(MOTION_MAP), self.src, "WorldMotion map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
