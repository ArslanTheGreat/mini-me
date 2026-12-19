"""Pass 53 round 12: the saved and snapshot met lists hold each known id once with no duplicates."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, snapshot_src, saved_src, STRICT_SNAP, STRICT_SAVED, clean_met, met_list, roster_rows


class T(unittest.TestCase):
    def test_saved_met_list_has_no_duplicates(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        snap = snapshot_src(src)
        self.assertIn(STRICT_SNAP, snap)
        self.assertIn("for _, g in ipairs(Roster.all) do", snap)
        self.assertIn("table.insert(met, g.id)", snap)
        self.assertIn(STRICT_SAVED, saved_src(src))
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True, "sable": True}, rows)
        out = met_list(met, rows)
        self.assertEqual(out, [r["id"] for r in rows if r["id"] in {"mica", "sable"}])
        self.assertEqual(len(out), len(set(out)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
