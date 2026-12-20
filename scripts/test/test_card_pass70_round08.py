"""Target 2 no stuck ride pose: card stays upright and normal offset returns after unmount."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_ride_no_stuck_pose(self) -> None:
        report_text(self)
        loop = loop_src()
        self.assertIn("c.part.CFrame = uprightCFrame(now)", loop)
        self.assertIn("lastRiding = false", between(comp(), "player.CharacterAdded:Connect(function()", "-- ---------------------------------------------------------------- the trail"))
        self.assertIn("lastRiding = false", between(comp(), "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail"))
        self.assertGreaterEqual(model_ride_aside((0, 0, 0), (6.4, -1.7, 5.8), 1)[0], 4.2)
        self.assertEqual(model_ride_aside((0, 0, 0), (4.8, -1.7, 5.8), 1), (4.8, -1.7, 5.8))

if __name__ == "__main__":
    unittest.main(verbosity=2)
