"""Pass 54 round 20: TownFolk copies stay identical, seats stay pass 53, looks avoid the seat."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("TownFolk")
        self.assertEqual(H.text(a), H.text(b))
        rows = H.looks()
        self.assertEqual((rows["well_keeper"]["x"], rows["well_keeper"]["z"]), (4180, 768))
        self.assertEqual((rows["queue_one"]["x"], rows["queue_one"]["z"]), (4198, 792))
        self.assertEqual((rows["queue_two"]["x"], rows["queue_two"]["z"]), (4208, 798))
        self.assertEqual((rows["sweeper"]["x"], rows["sweeper"]["z"]), (4176, 798))
        self.assertEqual((rows["well_keeper"]["look_x"], rows["well_keeper"]["look_z"]), (4151, 758))
        for ident, r in rows.items():
            self.assertNotEqual((r["look_x"], r["look_z"]), (r["x"], r["z"]), ident)

if __name__ == "__main__":
    unittest.main()
