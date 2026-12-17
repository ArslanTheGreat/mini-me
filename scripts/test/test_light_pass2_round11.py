"""Pass 2 round 11: the Seam glow rig light was the hottest light near the seam floor.

Fresh fault (topic 2): AreaLight's "Seam glow" point light ran Brightness 1.4 at Range 16, a cold
cyan pool on the seam floor. It drops to Brightness 1.1, inside the cap with headroom, in BETA and
the map copy. All AreaLight rig lights still sit under the Brightness 1.6 / Range 40 caps.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

AREA = h.BETA / "server" / "AreaLight.luau"
AREA_MAP = h.MAP / "Server" / "AreaLight.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class AreaLightTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(AREA)

    def test_seam_glow_is_softer(self) -> None:
        m = re.search(r'point\("Seam glow", Vector3\.new\([^)]*\), ([0-9.]+), ([0-9.]+), SEAM\)', self.src)
        self.assertIsNotNone(m, "the Seam glow rig light is missing")
        assert m is not None
        brightness, light_range = float(m.group(1)), float(m.group(2))
        self.assertLessEqual(brightness, 1.2, f"Seam glow brightness {brightness} is still a hot pool")
        self.assertGreaterEqual(brightness, 0.9, f"Seam glow brightness {brightness} is too low to read")
        self.assertLessEqual(light_range, 18, f"Seam glow range {light_range} is too long")

    def test_every_rig_light_is_inside_the_cap(self) -> None:
        bad = []
        for m in re.finditer(r'(?:spot|point)\(\s*"[^"]+",\s*(?:Vector3\.new\([^)]*\)|[A-Za-z_][\w.+ ]*),\s*([0-9.]+),\s*([0-9.]+),', self.src):
            brightness, light_range = float(m.group(1)), float(m.group(2))
            if brightness > h.MAX_BRIGHTNESS or light_range > h.MAX_RANGE:
                bad.append(f"{m.group(0)[:70]} -> {brightness}/{light_range}")
        self.assertEqual([], bad, "rig lights above the cap: " + "; ".join(bad))

    def test_the_other_rig_lights_stay(self) -> None:
        self.assertIn('point("Mouth light", Vector3.new(4000, 15, 746), 1.3, 26, WARM)', self.src)
        self.assertIn('spot("Street sky fill", Vector3.new(3900, 120, 902), 0.12, 36', self.src)

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(AREA_MAP), self.src, "AreaLight map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
