"""Pass 17 round 9: dark core plate behind the page title boosts title contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_page_title_core(self) -> None:
        check_pin(self, '"Page title core"',
            '\tlocal pageTitleCore = frame(page, "Page title core", UDim2.fromScale(0.09, 0.05), UDim2.fromScale(0.82, 0.10), INK)\n'
            '\tpageTitleCore.BackgroundTransparency = 0.3\n'
            '\tpageTitleCore.ZIndex = 2',
            'heading.TextSize = 16', 'local abilityName = abilityParts(g)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
