"""Pass 16 round 16: bold rank colour lead block inside the ability pill."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round16(unittest.TestCase):
    def test_page_pill_lead(self) -> None:
        check_pin(
            self, "Page pill lead",
            '\tlocal pagePillLead = frame(page, "Page pill lead", UDim2.fromScale(0.07, 0.22), UDim2.fromScale(0.018, 0.07), rank.colour)\n'
            '\tpagePillLead.BackgroundTransparency = 0.35\n'
            '\tpagePillLead.ZIndex = 4',
            'pagePillEdge.ZIndex = 5', 'local pageRank = frame(page',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
