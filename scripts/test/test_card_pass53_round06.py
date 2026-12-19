"""Pass 53 round 06: count, party edge and tier/family counts read the unlocked met state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, between, roster_rows, tier_counts, family_counts
from card_pass53_pin import SERVER, MAP_SERVER, DUP_GUARD, clean_met


class T(unittest.TestCase):
    def test_count_party_and_tabs_follow_unlock(self) -> None:
        server = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(DUP_GUARD, server)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(client)
        self.assertIn("local metCount, total = 0, 0", grid)
        self.assertIn("CardArt.binderSummary(metCount, total)", grid)
        self.assertIn("CardArt.binderSummary(visibleMet, visibleTotal)", grid)
        self.assertIn('head.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)', grid)
        edge = between(client, "local function drawEdge()", "local function makeTier")
        self.assertIn("local party = type(state.party) == \"table\" and state.party or {}", edge)
        self.assertIn("local g = girlById(party[i])", edge)
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True}, rows)
        self.assertEqual(sum(1 for v in met.values() if v), 2)
        self.assertEqual(tier_counts([dict(r, met=met[r["id"]]) for r in rows]), {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertEqual(family_counts([dict(r, met=met[r["id"]]) for r in rows]), {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7})


if __name__ == "__main__":
    unittest.main(verbosity=2)
