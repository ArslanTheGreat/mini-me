"""Pass 49 round 11: the bottom bond and heritage boxes are tall enough for 14 px text at 320."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, page_metrics


class T(unittest.TestCase):
    def test_bottom_boxes_tall_enough(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        page = src[src.index("function CardArt.page("):]
        m = re.search(r'local bondLine = text\(page, "Bond line", \{ x = 0\.09, y = ([0-9.]+), w = 0\.82, h = ([0-9.]+) \}', page)
        self.assertIsNotNone(m)
        by, bh = float(m.group(1)), float(m.group(2))
        m2 = re.search(r'heritageLine\.Position = UDim2\.fromScale\(0\.09, ([0-9.]+)\)', page)
        m3 = re.search(r'heritageLine\.Size = UDim2\.fromScale\(0\.82, ([0-9.]+)\)', page)
        self.assertIsNotNone(m2)
        self.assertIsNotNone(m3)
        hy, hh = float(m2.group(1)), float(m3.group(1))
        page_w, page_h = page_metrics(320)
        self.assertGreaterEqual(bh * page_h, size, (bh, page_h))
        self.assertGreaterEqual(hh * page_h, size, (hh, page_h))
        self.assertLessEqual(by + bh, hy + 0.002)
        self.assertLessEqual(hy + hh, 1.0)
        self.assertIn('local bondLinePlate = frame(page, "Bond line plate", UDim2.fromScale(0.09, 0.882), UDim2.fromScale(0.82, 0.052), INK)', page)
        self.assertIn('local heritagePlate = frame(page, "Heritage plate", UDim2.fromScale(0.09, 0.935), UDim2.fromScale(0.82, 0.052), INK)', page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
