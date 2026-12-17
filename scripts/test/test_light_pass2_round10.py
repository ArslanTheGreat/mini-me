"""Pass 2 round 10: the map's hoverboard underglow read 2.2 from the shared Config in source.

Fresh fault (topic 3): projects/hidden-gems/Server/ItemVisuals.luau set the underglow
PointLight to spec.glowBrightness, and the shared Config (read-only, Boofy's list) says 2.2,
above the 1.6 cap. The light builder now clamps the value at the light itself, so the map source
is inside the cap without touching the read-only Config. The map belt lantern in Outfitters.luau
is also a read-only file and stays capped at runtime by MoodLight.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

VISUALS = h.MAP / "Server" / "ItemVisuals.luau"
OUTFITTERS = h.MAP / "Server" / "Top" / "Outfitters.luau"
CFG_BETA = h.BETA / "shared" / "Config.luau"
CFG_MAP = h.MAP / "Shared" / "Config.luau"


class MapLightBuilderTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(VISUALS)

    def test_underglow_brightness_is_clamped_at_the_light(self) -> None:
        m = re.search(r"light\.Brightness = (math\.min\([^\n]+)", self.src)
        self.assertIsNotNone(m, "ItemVisuals underglow brightness is not clamped")
        assert m is not None
        expr = m.group(1)
        self.assertIn("spec.glowBrightness", expr, "underglow no longer reads the board spec")
        cap = re.search(r"math\.min\(spec\.glowBrightness,\s*([0-9.]+)\)", expr)
        self.assertIsNotNone(cap, f"underglow clamp is not a math.min on the cap: {expr}")
        assert cap is not None
        self.assertLessEqual(float(cap.group(1)), h.MAX_BRIGHTNESS, f"underglow clamp {cap.group(1)} is above the cap")
        self.assertGreaterEqual(float(cap.group(1)), 1.0, "underglow clamp is too dim to read")

    def test_underglow_range_is_inside_the_cap(self) -> None:
        m = re.search(r"light\.Range = spec\.glowRange", self.src)
        self.assertIsNotNone(m, "underglow range is not read from the board spec any more")
        cfg = h.text(CFG_MAP)
        rng = float(re.search(r"glowRange = ([0-9.]+)", cfg).group(1))
        self.assertLessEqual(rng, h.MAX_RANGE, f"glowRange {rng} in the shared Config is above the range cap")

    def test_read_only_config_and_outfitters_are_untouched(self) -> None:
        cfg_beta = h.text(CFG_BETA)
        cfg_map = h.text(CFG_MAP)
        self.assertIn("glowBrightness = 2.2", cfg_beta, "read-only shared Config.luau changed in BETA")
        self.assertIn("glowBrightness = 2.2", cfg_map, "read-only shared Config.luau changed in the map")
        self.assertIn("light.Brightness=C.brightness", h.text(OUTFITTERS),
                      "read-only map Outfitters.luau changed; its belt lantern is capped at runtime by MoodLight")


if __name__ == "__main__":
    unittest.main()
