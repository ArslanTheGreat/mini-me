"""Pass 54 round 07: TalkBox hide respects a forced close even after More paging."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s = H.text(p)
            self.assertIn("local forceHide = false", s, p)
            self.assertIn("if suppressNextHide and not forceHide then", s, p)

if __name__ == "__main__":
    unittest.main()
