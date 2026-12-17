"""Pass 2 round 8: window glass in two palettes was luma 0.63, above the 0.60 world-part cap.

Fresh fault (topic 4): WorldPaint.classifyBuilt and RusticLook's glass rule both returned
132,168,156 for every window, pane and glass part, and WorldPaint also listed that colour in
PALETTE_LIST. That is 0.63 luma, so a window was brighter than the dim-hazy rule allows.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

PAINT = h.BETA / "server" / "WorldPaint.luau"
PAINT_MAP = h.MAP / "Server" / "WorldPaint.luau"
LOOK = h.BETA / "server" / "RusticLook.luau"
LOOK_MAP = h.MAP / "Server" / "RusticLook.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class WindowGlassTest(unittest.TestCase):
    def test_window_glass_is_muted(self) -> None:
        for path in (PAINT, LOOK):
            src = h.text(path)
            self.assertNotIn("Color3.fromRGB(132, 168, 156)", src, f"{path.name}: window glass is still 132,168,156")
            m = re.search(r'string\.find\(n, "window"\).*?return Color3\.fromRGB\((\d+), (\d+), (\d+)\), ([A-Za-z.]+)', src, re.S)
            self.assertIsNotNone(m, f"{path.name}: window glass rule is missing")
            assert m is not None
            colour = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
            self.assertLessEqual(h.luma(colour), 0.56, f"{path.name}: window glass {colour} luma {h.luma(colour):.2f}")
            self.assertGreaterEqual(h.luma(colour), 0.30, f"{path.name}: window glass {colour} is too dark to read")
            self.assertIn("Glass", m.group(4), f"{path.name}: window glass is no longer Glass material")

    def test_world_paint_palette_list_matches_the_new_glass(self) -> None:
        src = h.text(PAINT)
        m = re.search(r"return Color3\.fromRGB\((\d+), (\d+), (\d+)\), M\.Glass", src)
        self.assertIsNotNone(m)
        assert m is not None
        colour = f"Color3.fromRGB({m.group(1)}, {m.group(2)}, {m.group(3)})"
        palette = src[src.index("local PALETTE_LIST = {"):]
        palette = palette[:palette.index("\n}")]
        self.assertIn(colour, palette, "PALETTE_LIST still lists another glass colour")

    def test_water_and_flame_stay(self) -> None:
        paint = h.text(PAINT)
        self.assertIn("water = Color3.fromRGB(86, 110, 104)", paint, "WorldPaint water colour changed")
        self.assertIn("flame = Color3.fromRGB(195, 146, 82)", paint, "WorldPaint flame colour changed")

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(PAINT_MAP), h.text(PAINT), "WorldPaint map copy must match BETA")
        self.assertEqual(h.text(LOOK_MAP), h.text(LOOK), "RusticLook map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
