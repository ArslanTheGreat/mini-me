"""Pass 51 round 12: selected highlight and detail behave on both met and not-met cards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src


class T(unittest.TestCase):
    def test_selected_and_detail_both_states(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        self.assertIn("local selected = detail and detail.Visible and detailGirlId ~= nil and girl.id == detailGirlId", grid)
        self.assertIn('slot:SetAttribute("CardSelected", selected)', grid)
        self.assertIn('selectedCap.Name = "Selected cap"', grid)
        self.assertIn('selectedFoot.Name = "Selected foot"', grid)
        self.assertIn("if not girl.met and girl.id ~= nil and not", grid)
        lock = grid.index("if not girl.met and girl.id ~= nil and not")
        branch = grid[lock:]
        self.assertIn("local lockedButton = Instance.new(\"TextButton\")", branch)
        self.assertIn("openDetail(girl)", branch)
        self.assertLess(grid.index('slot:SetAttribute("CardSelected", selected)'), grid.index('if not girl.met and girl.id ~= nil and not'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
