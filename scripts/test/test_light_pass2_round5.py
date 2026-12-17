"""Pass 2 round 5: the seam entry low walls were painted the same stone as the town and glared.

Fresh fault (topic 2): WorldPaint.classifyBuilt sent every low wall through the generic stone
rule (stoneGrey or stoneWarm), so the entry stair low wall and its cousins rendered cream-bright
under the seam lamp. A new darker stoneLow rule takes the low walls first.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

PAINT = h.BETA / "server" / "WorldPaint.luau"
PAINT_MAP = h.MAP / "Server" / "WorldPaint.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LowWallPaintTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(PAINT)
        self.palette = self.src[self.src.index("local P = {"):]
        self.palette = self.palette[:self.palette.index("\n}")]
        self.built = self.src[self.src.index("local function classifyBuilt(p)"):]
        self.built = self.built[:self.built.index("local function classifyNature")]

    def test_stone_low_is_a_dark_warm_stone(self) -> None:
        self.assertIn("stoneLow = Color3.fromRGB(", self.palette, "WorldPaint has no stoneLow entry")
        colour = h.rgb_of(self.palette, "stoneLow")
        self.assertLessEqual(h.luma(colour), 0.36, f"stoneLow {colour} luma {h.luma(colour):.2f} is still bright")
        self.assertGreaterEqual(h.luma(colour), 0.20, f"stoneLow {colour} is so dark the shape is lost")
        r, g, b = colour
        self.assertGreaterEqual(r, g, "stoneLow lost its warm order")
        self.assertGreaterEqual(g, b, "stoneLow lost its warm order")

    def test_low_walls_take_stone_low_before_the_generic_stone_rules(self) -> None:
        low = self.built.index('string.find(n, "low wall")')
        flat = self.built.index("if flat or string.find")
        self.assertLess(low, flat, "the low wall rule must come before the generic stone rules")
        block = self.built[low:self.built.index("end", low) + 3]
        self.assertIn("P.stoneLow", block, "the low wall rule does not return stoneLow")

    def test_stone_low_is_in_the_palette_list(self) -> None:
        self.assertIn("P.stoneLow", self.src[self.src.index("local PALETTE_LIST = {"):], "stoneLow missing from PALETTE_LIST")

    def test_guards_stay(self) -> None:
        self.assertIn('d:FindFirstAncestor("Tier_vault")', self.src, "the vault tier guard must stay")
        self.assertIn("Cut face", self.src, "the seam cut face skip must stay")

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(PAINT_MAP), self.src, "WorldPaint map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
