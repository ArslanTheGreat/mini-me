"""Pass 43 round 12: B does not toggle cards while a talk box or other non-reveal overlay is open; pass 60 lets B toggle during a reveal while the reveal still hides them."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_b_ignored_during_overlay(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        start = src.index("if input.KeyCode == Enum.KeyCode.B then")
        block = src[start:src.index("changedEvent.OnClientEvent:Connect")]
        guard = "if overlayOpen() and not revealOverlayOpen() then\n\t\t\treturn\n\t\tend"
        self.assertIn(guard, block)
        self.assertIn("cardsOn = not cardsOn", block)
        self.assertLess(block.index(guard), block.index("cardsOn = not cardsOn"))
        self.assertIn('print(string.format("[Companions] floating cards %s", cardsOn and "on" or "off"))', block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
