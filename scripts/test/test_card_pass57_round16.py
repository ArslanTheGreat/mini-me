"""Pass 57 round 16: setting the party to the same list is a no-op with no extra push or save."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import SERVER, MAP_SERVER, read, mirror, between

class T(unittest.TestCase):
    def test_same_party_noop(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = between(src, "function Cards.setParty(player: Player, list)", "function Cards.setMode(player: Player, girlId: string, mode: string)")
        self.assertIn('if type(s.party) ~= "table" then s.party = { STARTER } end', block)
        self.assertIn("local same = #nextParty == #s.party", block)
        self.assertIn("if same then", block)
        self.assertIn("return true", block)
        self.assertLess(block.index("local same = #nextParty == #s.party"), block.index("s.party = nextParty"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
