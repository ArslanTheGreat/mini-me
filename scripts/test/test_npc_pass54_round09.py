"""Pass 54 round 09: TalkBox walk-away forces hide before the close call."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s = H.text(p)
            a = s.index("if okMoved and moved then")
            b = s.index("TalkBox.hide()", a)
            self.assertIn("forceHide = true", s[a:b], p)

if __name__ == "__main__":
    unittest.main()
