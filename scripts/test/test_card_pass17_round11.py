"""Pass 17 round 11: dark core plate behind description text boosts sentence contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_sentence_plate(self) -> None:
        check_pin(self, '"Sentence plate"',
            '\tlocal sentencePlate = frame(page, "Sentence plate", UDim2.fromScale(0.09, 0.35), UDim2.fromScale(0.82, 0.36), INK)\n'
            '\tsentencePlate.BackgroundTransparency = 0.35\n'
            '\tsentencePlate.ZIndex = 2',
            'descriptionStrap.ZIndex = 4', 'local sentenceRaw = type(g.ability)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
