"""Pass 57 round 12: an older respawn callback cannot redraw after a newer respawn starts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import COMP, MAP_COMP, read, mirror, between

class T(unittest.TestCase):
    def test_respawn_token_guard(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "player.CharacterAdded:Connect(function()", "player.CharacterRemoving:Connect(function()")
        self.assertIn("if token ~= spawnToken then\n\t\treturn\n\tend", block)
        wait_at = block.index("task.wait(0.6)")
        guard_at = block.index("if token ~= spawnToken then")
        self.assertLess(wait_at, guard_at)
        self.assertLess(guard_at, block.index("refresh()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
