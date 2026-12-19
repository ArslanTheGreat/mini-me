"""Pass 43 round 20: server addBond guards the reveal FireClient call in pcall."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_reveal_fireclient_pcall(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("function Cards.addBond(player: Player, girlId: string, amount, source: string)"):src.index("function Cards.meet(player: Player, girlId: string)")]
        self.assertIn("if revealEvent then", block)
        self.assertIn("pcall(function()\n\t\t\t\trevealEvent:FireClient(player, Cards.state(player), girlId)\n\t\t\tend)", block)
        self.assertLess(block.index("if revealEvent then"), block.index("pcall(function()\n\t\t\t\trevealEvent:FireClient"))
        self.assertIn("persist(player)", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
