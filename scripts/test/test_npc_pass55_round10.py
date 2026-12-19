"""Pass 55 round 10: TownFolk copies match and loops still wrap to waypoint one."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("TownFolk")
        self.assertEqual(H.text(a), H.text(b))
        self.assertIn("Pass 55 target 2", H.text(a))
        people = H.text(H.pair("People")[0])
        self.assertIn("entry.index = entry.index % #entry.waypoints + 1", people)

if __name__ == "__main__":
    unittest.main()
