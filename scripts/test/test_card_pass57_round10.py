"""Pass 57 round 10: CharacterRemoving clears the old trail and cancels a pending respawn refresh."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import COMP, MAP_COMP, read, mirror, between

class T(unittest.TestCase):
    def test_removing_clears_trail_and_token(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local spawnToken = 0", src)
        block = between(src, "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail")
        self.assertIn("spawnToken += 1", block)
        self.assertIn("table.clear(smoothed)", block)
        self.assertIn("hideAllCards()", block)
        self.assertLess(block.index("spawnToken += 1"), block.index("hideAllCards()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
