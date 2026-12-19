"""Pass 47 round 12: Reveal for a card hidden with B does not error and does not turn floating cards back on."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_reveal_hidden_b_safe(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("revealEvent.OnClientEvent:Connect(function(fresh"):]
        end = block.index("player.CharacterAdded:Connect")
        block = block[:end]
        self.assertIn("local redrawOk, redrawErr = pcall(redraw)", block)
        self.assertIn("if not redrawOk then", block)
        self.assertNotIn("cardsOn = true", block)
        self.assertNotIn("cardsOn = not cardsOn", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
