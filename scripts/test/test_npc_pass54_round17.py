"""Pass 54 round 17: every TownFolk look target faces the moved find row where players stand."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        cpx = H.row_center("cutting")
        ppx = H.row_center("plaza")
        for ident in ("shopkeeper", "queue_one", "queue_two", "well_keeper", "smith", "walker_one", "sweeper"):
            self.assertGreater(H.facing(ident, *cpx), 0.85, ident)
        for ident in ("walker_two", "sitter"):
            self.assertGreater(H.facing(ident, *ppx), 0.85, ident)

if __name__ == "__main__":
    unittest.main()
