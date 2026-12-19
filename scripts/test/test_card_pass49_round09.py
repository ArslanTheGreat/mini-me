"""Pass 49 round 09: detail page text pairs keep 4.5:1 contrast and facts stops shrinking."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, ROSTER, read, mirror, line_size, contrast, blend, tint


class T(unittest.TestCase):
    def test_detail_contrast_and_facts_size(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        page = src[src.index("function CardArt.page("):]
        self.assertIn("facts.TextScaled = false", page)
        self.assertIn("facts.TextSize = CardArt.LINE_SIZE", page)
        self.assertIn("tint(trimOf(g), PAGE_INK, 0.72)", page)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        ink, frame, textbox = (18, 16, 14), (62, 54, 48), (22, 19, 17)
        facts_bg = blend(ink, frame, 0.4)
        colours = {"Rough": (206, 212, 214), "Polished": (138, 206, 120), "Lustrous": (78, 224, 230), "Radiant": (176, 132, 242), "Prism": (255, 255, 255)}
        for name, colour in colours.items():
            self.assertGreaterEqual(contrast(colour, facts_bg), 4.5, name)
        self.assertGreaterEqual(contrast((228, 222, 212), textbox), 4.5)
        self.assertGreaterEqual(contrast((252, 248, 238), facts_bg), 4.5)
        roster = read(ROSTER)
        trims = [tuple(map(int, m.groups())) for m in re.finditer(r"trim = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", roster)]
        self.assertEqual(len(trims), 43)
        for trim in trims:
            raw = tint(trim, (246, 240, 230), 0.72)
            shown = blend(raw, facts_bg, 0.75)
            self.assertGreaterEqual(contrast(shown, facts_bg), 4.5, trim)


if __name__ == "__main__":
    unittest.main(verbosity=2)
