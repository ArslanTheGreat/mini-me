"""Pass 55 round 15: NpcTalk copies match with both all-hold clear calls."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("NpcTalk")
        self.assertEqual(H.text(a), H.text(b))
        self.assertGreaterEqual(H.text(a).count("releaseStaleTalks(player, nil)"), 2)
        self.assertIn("Pass 55 target 3", H.text(a))

if __name__ == "__main__":
    unittest.main()
