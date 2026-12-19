"""Pass 44 round 12: the B toggle applies the same visibility rule on the same frame; pass 60 allows the toggle during a reveal but keeps cards hidden under it."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_b_same_frame_visibility(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        start = src.index("if input.KeyCode == Enum.Code.B then") if False else src.index("if input.KeyCode == Enum.KeyCode.B then")
        block = src[start:src.index("changedEvent.OnClientEvent:Connect")]
        self.assertIn("if overlayOpen() and not revealOverlayOpen() then\n\t\t\treturn\n\t\tend", block)
        self.assertIn("cardsOn = not cardsOn", block)
        self.assertIn("applyCardVisibility()", block)
        self.assertLess(block.index("cardsOn = not cardsOn"), block.index("applyCardVisibility()"))
        self.assertLess(block.index("applyCardVisibility()"), block.index('print(string.format("[Companions] floating cards'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
