"""Pass 62 round 03: an overlong title falls back to 12 px with the whole name, never dots."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_title_fallback_never_clips(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(src)
        start = draw.index("if not CardArt.heroNameFits(displayName) then")
        block = draw[start:]
        for token in ("heroName.TextSize = CardArt.NAME_FALLBACK", "heroName.TextTruncate = Enum.TextTruncate.None", "heroName.Text = displayName", 'heroName:SetAttribute("NameSize", heroName.TextSize)'):
            self.assertIn(token, block, token)
        self.assertIn("heroName.Text = CardArt.faceNameText(displayName)", draw)
        self.assertIn("CardArt.heroNameFits = heroNameFits", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
