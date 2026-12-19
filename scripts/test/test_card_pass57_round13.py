"""Pass 57 round 13: a bad card-swap payload cannot break the Changed redraw or card visibility."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import COMP, MAP_COMP, read, mirror, between

class T(unittest.TestCase):
    def test_changed_redraw_is_guarded(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "changedEvent.OnClientEvent:Connect(function(fresh)", "if revealEvent then")
        self.assertIn("local redrawOk, redrawErr = pcall(redraw)", block)
        self.assertIn('print("[Companions] changed refresh skipped: " .. tostring(redrawErr))', block)
        self.assertIn("applyCardVisibility()", block)
        self.assertLess(block.index("pcall(redraw)"), block.index("applyCardVisibility()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
