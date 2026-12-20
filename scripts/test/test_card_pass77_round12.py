"""Pass 77 round 12: watchPicture hides a missing installed file before pending and keeps preload ready path."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_watch_picture_file_hook(self) -> None:
        art = read(CARDART)
        watch = art[art.index("local function hideBrokenPicture(picture)"):art.index("CardArt.watchPicture = watchPicture")]
        for token in ('GetAttribute("AssetPath")', 'type(CardArt.artFileExists) == "function"',
                      "pcall(CardArt.artFileExists, path)", "hideBrokenPicture(picture)", "return false",
                      "PreloadAsync({ picture })", 'SetAttribute("LoadState", "ready")'):
            self.assertIn(token, watch, token)
        self.assertLess(watch.index("hideBrokenPicture(picture)"), watch.index('SetAttribute("LoadState", "pending")'),
                        "a missing file must fall back before the picture is marked pending")
        self.assertIn("CardArt.artFileExists = nil", art)

if __name__ == "__main__":
    unittest.main(verbosity=2)
