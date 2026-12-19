"""Pass 16 round 17: bold rank colour strap on the left edge of the description box."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round17(unittest.TestCase):
    def test_description_strap(self) -> None:
        check_pin(
            self, "Description strap",
            '\tlocal descriptionStrap = frame(page, "Description strap", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.03, 0.38), rank.colour)\n'
            '\tdescriptionStrap.BackgroundTransparency = 0.4\n'
            '\tdescriptionStrap.ZIndex = 4',
            'sentenceAccent.ZIndex = 3', 'local sentenceRaw = type(g.ability)',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
