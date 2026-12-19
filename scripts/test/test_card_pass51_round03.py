"""Pass 51 round 03: not-met cards clear hidden attributes and the asset path."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, read, mirror, draw_src


class T(unittest.TestCase):
    def test_not_met_attributes_cleared(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(src)
        for token in (
            'root:SetAttribute("Rank", nil)',
            'root:SetAttribute("Token", nil)',
            'root:SetAttribute("Word", nil)',
            'picture:SetAttribute("AssetPath", nil)',
        ):
            self.assertIn(token, draw, token)
        self.assertLess(draw.index('root:SetAttribute("Word", word)'), draw.index('root:SetAttribute("Word", nil)'))
        self.assertLess(draw.index('picture:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))'), draw.index('picture:SetAttribute("AssetPath", nil)'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
