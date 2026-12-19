"""Pass 56 round 05: cardart draw art window comment matches picture constants."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_draw_art_window_comment_matches_picture_constants(self) -> None:
        src = read(ART)
        pic = re.search(r"CardArt\.PICTURE = \{ x = (\d+), y = (\d+), w = (\d+), h = (\d+) \}", src)
        block = between(src, "-- 2. the art window:", "local art = frame")
        self.assertIn(f"{pic.group(3)} x {pic.group(4)} at {pic.group(1)}, {pic.group(2)}", block)
        self.assertNotIn("60 x 56 at 6, 6", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
