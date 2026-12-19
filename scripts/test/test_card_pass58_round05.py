"""Pass 58 round 05: the page exposes the real roster total and found count as count attributes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src

class T(unittest.TestCase):
    def test_roster_total_attributes(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        for token in ('countLabel:SetAttribute("RosterTotal", #Roster.all)', 'countLabel:SetAttribute("FoundCount", metCount)'):
            self.assertIn(token, grid, token)
        self.assertIn('countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)', grid)

if __name__ == "__main__":
    unittest.main(verbosity=2)
