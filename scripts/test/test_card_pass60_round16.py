"""Pass 60 round 16: companion party state drops ids whose girl is not in the fresh state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_companion_party_drops_missing_girls(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        san = sanitize_src(src)
        self.assertIn("local known = {}", san)
        self.assertIn("for _, g in ipairs(girls) do", san)
        self.assertIn("known[g.id] = true", san)
        self.assertIn('if type(id) == "string" and id ~= "" then', san)
        self.assertIn("if known[id] then", san)
        self.assertIn("table.insert(party, id)", san)
        self.assertIn("state.party = party", san)

if __name__ == "__main__":
    unittest.main(verbosity=2)
