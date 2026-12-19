"""Pass 54 round 12: TalkBox keeps its close message and both copies match."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("TalkBox")
        self.assertEqual(H.text(a), H.text(b))
        s = H.text(a)
        self.assertIn("if not quietClose then", s)
        self.assertEqual(1, s.count("local forceHide = false"))
        self.assertEqual(1, s.count("forceHide = true"))
        self.assertEqual(1, s.count("suppressNextHide and not forceHide"))

if __name__ == "__main__":
    unittest.main()
