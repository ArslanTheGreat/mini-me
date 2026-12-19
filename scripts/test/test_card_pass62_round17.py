"""Pass 62 round 17: tapping a locked card absorbs the tap and opens no detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_locked_tap_opens_nothing(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = locked_handler_src(src)
        self.assertIn('local lockedButton = Instance.new("TextButton")', block)
        self.assertIn("lockedButton.Active = true", block)
        self.assertIn("lockedButton.Activated:Connect(function()", block)
        self.assertIn("if touchDragMoved then", block)
        self.assertIn("if touchDragCooldown() then", block)
        self.assertIn("-- Pass 62: a locked card absorbs the tap and opens nothing.", block)
        self.assertNotIn("openDetail(girl)", block)
        self.assertNotIn("openDetail(", block)
        self.assertNotIn("claimCardTap", block)
        self.assertNotIn("releaseCardTap", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
