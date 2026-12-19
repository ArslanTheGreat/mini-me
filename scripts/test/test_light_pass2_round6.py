"""Pass 2 round 6: the stair lanterns were the hottest lights left in the seam.

Fresh fault (topic 2): the VillageCavern lantern helper ran its PointLight at Brightness 1.3 and
Range 26, so every stair lantern and the mouth lanterns around the seam entry wall washed it
bright. The helper drops to Brightness 1.0 and Range 22, inside the cap and below the glare line,
in both the BETA source and the patched HL/LM map copy.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

CAVERN = h.BETA / "server" / "VillageCavern.luau"
CAVERN_MAP = h.MAP / "Server" / "VillageCavern.luau"


def lantern_block(src: str) -> str:
    start = src.index("local function lantern(parent: Instance, cf: CFrame)")
    return src[start:src.index("\nend", start)]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LanternLightTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(CAVERN)
        self.lantern = lantern_block(self.src)

    def test_lantern_light_is_inside_the_cap_with_headroom(self) -> None:
        brightness = float(re.search(r"light\.Brightness = ([0-9.]+)", self.lantern).group(1))
        light_range = float(re.search(r"light\.Range = ([0-9.]+)", self.lantern).group(1))
        self.assertLessEqual(brightness, 1.1, f"lantern brightness {brightness} is still a hot lamp")
        self.assertGreaterEqual(brightness, 0.8, f"lantern brightness {brightness} is too low to read the stairs")
        self.assertLessEqual(light_range, 22, f"lantern range {light_range} still reaches the entry wall")
        self.assertLessEqual(light_range, 18, f"lantern range {light_range} is above the brightness pass 1 value")
        self.assertGreaterEqual(light_range, 16, f"lantern range {light_range} is too short for the stair run")

    def test_old_hot_lantern_values_are_gone(self) -> None:
        self.assertNotIn("light.Brightness = 1.3", self.lantern, "the old lantern brightness is still written")
        self.assertNotIn("light.Range = 26", self.lantern, "the old lantern range is still written")

    def test_lantern_colour_and_shape_stay(self) -> None:
        self.assertIn("light.Color = Color3.fromRGB(195, 150, 100)", self.lantern, "lantern colour changed")
        self.assertIn("light.Shadows = false", self.lantern, "lantern shadows flag changed")
        self.assertIn('part(parent, "Lantern"', self.lantern, "the lantern bulb part is missing")

    def test_both_copies_hold_the_new_lantern_values(self) -> None:
        for path in (CAVERN, CAVERN_MAP):
            block = lantern_block(h.text(path))
            self.assertIn("light.Brightness = 0.8", block, f"{path.parent.parent.name}: lantern brightness not updated")
            self.assertIn("light.Range = 18", block, f"{path.parent.parent.name}: lantern range not updated")
            self.assertNotIn("light.Brightness = 1.3", block, f"{path.parent.parent.name}: old lantern brightness")
            self.assertNotIn("light.Range = 26", block, f"{path.parent.parent.name}: old lantern range")


if __name__ == "__main__":
    unittest.main()
