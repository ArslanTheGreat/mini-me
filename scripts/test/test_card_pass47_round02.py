"""Pass 47 round 02: Companion face cards listen to the Reveal event and redraw."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_companion_reveal_event(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn('local revealEvent = findWait(remotes, "Reveal", 20)', src)
        self.assertIn("revealEvent.OnClientEvent:Connect(function(fresh", src)
        block = src[src.index("revealEvent.OnClientEvent:Connect(function(fresh"):]
        blocker = block[:block.index("player.CharacterAdded:Connect")] if "player.CharacterAdded:Connect" in block else block
        self.assertIn("pcall(redraw)", blocker)


if __name__ == "__main__":
    unittest.main(verbosity=2)
