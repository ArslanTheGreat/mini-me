"""Pass 48 round 17: collection order follows Roster.tiers and the count reads X / 43 met."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import CLIENT, MAP_CLIENT, ROSTER, ART, MAP_ART, SERVER, MAP_SERVER, read, mirror, roster_rows, roster_rank_map, card_rank_map


class T(unittest.TestCase):
    def test_order_count_and_rank(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        mirror(self, ART, MAP_ART)
        server = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        roster = read(ROSTER)
        m = re.search(r"Roster\.tiers = \{([^}]+)\}", roster)
        self.assertIsNotNone(m)
        tiers = re.findall(r'"([^"]+)"', m.group(1))
        self.assertEqual(tiers, ["Prism", "Radiant", "Lustrous", "Polished", "Rough"])
        rows = roster_rows()
        counts = {tier: sum(1 for r in rows if r["rarity"] == tier) for tier in tiers}
        self.assertEqual(counts, {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18})
        self.assertEqual(sum(counts.values()), 43)
        ordered = [r["rarity"] for r in rows]
        expected = [tier for tier in tiers for _ in range(counts[tier])]
        self.assertEqual(ordered, expected)
        self.assertIn("for _, tier in ipairs(Roster.tiers) do", client)
        self.assertIn('string.format("%d / %d met"', read(ART))
        self.assertIn("for _, g in ipairs(Roster.all) do", server)
        ranks, card_ranks = roster_rank_map(), card_rank_map()
        for row in rows:
            self.assertEqual(card_ranks.get(row["rarity"]), ranks[row["rarity"]], row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
