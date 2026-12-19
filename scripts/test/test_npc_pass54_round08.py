"""Pass 54 round 08: TalkBox walk-away closes at the 10-stud talk reach, not 12."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("TalkBox"):
            s = H.text(p)
            self.assertIn("return (pos - talkAnchor).Magnitude > 10", s, p)
            self.assertNotIn("Magnitude > 12", s, p)

if __name__ == "__main__":
    unittest.main()
