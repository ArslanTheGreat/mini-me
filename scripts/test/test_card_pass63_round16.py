"""Pass 63 round 16: CardArt watches image loading and hides a broken picture without error."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_watch_picture_helpers(self) -> None:
        art = read(ART)
        self.assertIn("CardArt.watchPicture = watchPicture", art)
        self.assertIn("CardArt.hideBrokenPicture = hideBrokenPicture", art)
        watch = between(art, "local function hideBrokenPicture(picture)", "CardArt.watchPicture = watchPicture")
        for token in ('picture.Visible = false', 'picture.ImageTransparency = 1', 'SetAttribute("LoadState", "fallback")', 'PreloadAsync({ picture })', 'pcall(function()', 'SetAttribute("LoadState", "ready")'):
            self.assertIn(token, watch, token)
        self.assertNotIn("error(", watch)
        doc = report_text(self)
        for token in ("watchPicture", "hideBrokenPicture", "LoadState", "PreloadAsync"):
            self.assertIn(token, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
