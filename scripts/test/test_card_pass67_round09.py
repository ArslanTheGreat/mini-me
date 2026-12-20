"""Target 3 source keeps party clean on swap while find prompt stays visible."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_party_swap_source_consistency(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        party_src = set_party_src(server)
        client = read(CLIENT)
        self.assertIn("local nextParty = cleanPartyList(list, s.met, false)", party_src)
        self.assertIn("s.party = nextParty", party_src)
        self.assertIn("push(player)", party_src)
        self.assertIn("persist(player)", party_src)
        edge = between(client, "local function drawEdge()", "-- ---------------------------------------------------------------- the collection page")
        self.assertIn("for _, f in ipairs(edgeCards) do", edge)
        self.assertIn("f:Destroy()", edge)
        self.assertIn("edgeCards = {}", edge)
        self.assertLess(edge.index("f:Destroy()"), edge.index("table.insert(edgeCards, slot)"))
        self.assertIn("prompt, the edge cards and the party", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
