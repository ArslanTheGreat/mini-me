"""Pass 16 round 14: bold rank colour title strap beside the page name."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round14(unittest.TestCase):
    def test_page_title_strap(self) -> None:
        check_pin(
            self, "Page title strap",
            '\tlocal pageTitleStrap = frame(page, "Page title strap", UDim2.fromScale(0.06, 0.05), UDim2.fromScale(0.02, 0.11), rank.colour)\n'
            '\tpageTitleStrap.BackgroundTransparency = 0.3\n'
            '\tpageTitleStrap.ZIndex = 4',
            'pageTitleAccent.ZIndex = 3', 'local pageDivider = frame(page, "Page divider"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
