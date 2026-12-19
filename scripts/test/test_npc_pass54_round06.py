"""Pass 54 round 06: NpcTalk BETA and map copies stay byte-identical with the sweep."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass54_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("NpcTalk")
        self.assertEqual(H.text(a), H.text(b))
        self.assertEqual(2, H.text(a).count("releaseStaleTalks(player, model)"))

if __name__ == "__main__":
    unittest.main()
