"""Pass 54 round 11: TalkBox hide drops the old talk anchor."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s = H.text(p)
            a = s.index("function TalkBox.hide()")
            b = s.index("local function build()")
            sec = s[a:b]
            self.assertIn("talkAnchor = nil", sec, p)
            self.assertLess(sec.index("hideAt = 0"), sec.index("talkAnchor = nil"), p)

if __name__ == "__main__":
    unittest.main()
