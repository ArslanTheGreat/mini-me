"""Pass 54 round 10: TalkBox walk-away clears the forced flag after hide."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s = H.text(p)
            a = s.index("if okMoved and moved then")
            b = s.index("TalkBox.hide()", a)
            c = s.index("return", b)
            self.assertIn("forceHide = false", s[b:c], p)

if __name__ == "__main__":
    unittest.main()
