"""Pass 53 round 10: duplicate meet never adds a duplicate party entry or exceeds three slots."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD, STRICT_PARTY, clean_party, roster_rows


class T(unittest.TestCase):
    def test_no_duplicate_party_entry(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(DUP_GUARD, meet_src(src))
        self.assertIn(STRICT_PARTY, src)
        rows = roster_rows()
        met = {r["id"]: r["id"] in {"mica", "sable", "orla"} for r in rows}
        party = clean_party(["mica", "sable", "sable", "orla", "mica", "bogus", 7, None], met, rows)
        self.assertEqual(party, ["mica", "sable", "orla"])
        self.assertEqual(len(party), len(set(party)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
