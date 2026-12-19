"""Pass 55 round 05: People copies match with the leave resume hook."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("People")
        self.assertEqual(H.text(a), H.text(b))
        self.assertIn("Pass 55 target 1: when a player leaves, resume every walker paused for that player.", H.text(a))

if __name__ == "__main__":
    unittest.main()
