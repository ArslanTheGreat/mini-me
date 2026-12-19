"""Pass 53 round 17: meeting two girls in one frame leaves a count of 2 / 43."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD, STRICT_STATE, clean_met, met_list, roster_rows
from card_pass51_pin import CLIENT, MAP_CLIENT, mirror as client_mirror, grid_src


class T(unittest.TestCase):
    def test_two_girls_one_frame_count_matches(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(DUP_GUARD, meet_src(src))
        self.assertIn(STRICT_STATE, src)
        client = read(CLIENT)
        client_mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(client)
        self.assertIn("if g.met then\n\t\t\tmetCount += 1", grid)
        self.assertIn("CardArt.binderSummary(metCount, total)", grid)
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True}, rows)
        self.assertEqual(len(met_list(met, rows)), 2)
        self.assertEqual(sum(1 for v in met.values() if v), 2)
        self.assertEqual(len(rows), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
