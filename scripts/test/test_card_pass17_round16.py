"""Pass 17 round 16: deeper dark stroke on the pill ability name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_pill_stroke_deep(self) -> None:
        check_pin(self, 'pillText.TextStrokeTransparency = 0.3',
            '\tpillText.TextStrokeTransparency = 0.3',
            'pillCore.ZIndex = 4', 'local pagePillEdge = frame(page, "Page pill edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
