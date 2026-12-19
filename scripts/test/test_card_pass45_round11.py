"""Pass 45 round 11: 1-3 party cards fit laptop 1280 and wide 1920 viewports with the right slot count."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror, projected_rect


class T(unittest.TestCase):
    def test_laptop_and_wide_placement(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function viewportOffset(index, viewW)", src)
        helper = src[src.index("local function viewportOffset(index, viewW)"):src.index("local function cardViewportLimit")]
        self.assertIn("if w < 430 and i == 1 then", helper)
        self.assertIn("viewW", helper)
        offsets = ((4.8, -1.7, 5.8), (10.2, -1.0, 6.2), (15.2, -1.7, 5.6))
        for w, h, visible in ((1280, 720, 3), (1920, 1080, 3)):
            for i, off in enumerate(offsets, 1):
                rect = projected_rect(off, w, h)
                if i <= visible:
                    self.assertGreaterEqual(rect[0], 8.0, (w, i, rect))
                    self.assertLessEqual(rect[2], w - 8.0, (w, i, rect))
                    self.assertGreaterEqual(rect[1], 12.0, (w, i, rect))
                    self.assertLessEqual(rect[3], h - 12.0, (w, i, rect))
        slots = src[src.index("local function partySlotLimit(viewW): number"):src.index("local function cardViewportLimit(): number")]
        wrapper = src[src.index("local function cardViewportSlots(viewW): number"):src.index("local function hideAllCards()")]
        self.assertIn("return partySlotLimit(viewW)", wrapper)
        self.assertIn("if w < 700 then\n\t\treturn 1\n\tend", slots)
        self.assertIn("if w < 1280 then\n\t\treturn 2\n\tend", slots)


if __name__ == "__main__":
    unittest.main(verbosity=2)
