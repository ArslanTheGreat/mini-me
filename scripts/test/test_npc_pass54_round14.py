"""Pass 54 round 14 refreshed: origin removed the dark_tier step, so no dark_tier Sedge hint remains."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertNotIn('dark_tier = { id = "well_keeper"', s, p)


if __name__ == "__main__":
    unittest.main()
