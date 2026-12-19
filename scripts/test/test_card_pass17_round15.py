"""Pass 17 round 15: dark stroke on the page heading makes the 16 px page name crisp."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_heading_stroke(self) -> None:
        check_pin(self, 'heading.TextStrokeColor3 = TITLE_BAR_INK',
            '\theading.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\theading.TextStrokeTransparency = 0.45',
            'pageTitleCore.ZIndex = 2', 'local abilityName = abilityParts(g)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
