"""Pass 17 round 17: dark stroke on the description sentence makes the 12 px text crisp."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_sentence_stroke(self) -> None:
        check_pin(self, 'sentence.TextStrokeColor3 = TITLE_BAR_INK',
            '\tsentence.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\tsentence.TextStrokeTransparency = 0.55',
            'sentence.TextSize = CardArt.LINE_SIZE', 'local statStrip = frame(page, "Page stat strip"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
