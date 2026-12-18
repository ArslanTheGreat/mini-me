"""Pass 17 round 5: deeper dark stroke on the card name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_name_stroke_deep(self) -> None:
        check_pin(self, 'nameLabel.TextStrokeTransparency = 0.35',
            '\tnameLabel.TextStrokeTransparency = 0.35',
            'nameLabel.ZIndex = 5', '-- 6. the second row of the footer')


if __name__ == "__main__":
    unittest.main(verbosity=2)
