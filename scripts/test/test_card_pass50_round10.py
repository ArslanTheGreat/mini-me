"""Pass 50 round 10: girl leaves party or order changes with no orphan or duplicate card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_rebuild_sweeps_orphans(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "local function rebuildCards()", "-- Pass 169")
        for token in ("for _, c in ipairs(cards) do", "c.part:Destroy()", "for _, child in ipairs(folder:GetChildren()) do", "child:Destroy()", "cards = {}", "table.clear(smoothed)", "local party = partyKey()", "lastParty = table.concat(party, \",\")"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
