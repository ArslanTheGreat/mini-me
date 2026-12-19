"""Pass 57 round 11: CharacterAdded clears trail before the wait so cards cannot fly across the map."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import COMP, MAP_COMP, read, mirror, between

class T(unittest.TestCase):
    def test_added_clear_before_wait(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()")
        self.assertIn("spawnToken += 1", block)
        self.assertIn("local token = spawnToken", block)
        self.assertLess(block.index("table.clear(smoothed)"), block.index("task.wait(0.6)"))
        self.assertLess(block.index("task.wait(0.6)"), block.index("refresh()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
