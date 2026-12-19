"""Pass 54 round 03: prompt talk closes any old speaker hold before opening."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s = H.text(p)
            b = s.index("prompt.Triggered:Connect(function(player)")
            c = s.index("last[player] = { who = model, at = now }", b)
            sec = s[b:c]
            self.assertIn("releaseStaleTalks(player, model)", sec, p)

if __name__ == "__main__":
    unittest.main()
