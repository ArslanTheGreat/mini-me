"""Pass 50 round 17: rejoin keeps valid party data and drops odd saved values."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_saved_rejoin_clean(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("local function finiteNumber(value, fallback)", src)
        block = between(src, "local function saved(player)", "local function of(player)")
        # Pass 58: a saved party no longer grants met; it keeps only ids already owned.
        for token in ("local rawMet", "local rawBond", "local rawMode", "local rawRevealed", "local rawParty", "orderedListIds(rawParty)", "c.met[id] == true", "finiteNumber(rawBond[g.id], 0)", "c.party = cleanPartyList(keptParty, c.met)"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
