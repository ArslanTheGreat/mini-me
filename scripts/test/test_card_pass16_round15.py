"""Pass 16 round 15: bold rank colour band under the page title row."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round15(unittest.TestCase):
    def test_page_title_band(self) -> None:
        check_pin(
            self, "Page title band",
            '\tlocal pageTitleBand = frame(page, "Page title band", UDim2.fromScale(0.06, 0.152), UDim2.fromScale(0.88, 0.014), rank.colour)\n'
            '\tpageTitleBand.BackgroundTransparency = 0.45\n'
            '\tpageTitleBand.ZIndex = 3',
            'pageTitleAccent.ZIndex = 3', 'local pageDivider = frame(page, "Page divider"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
