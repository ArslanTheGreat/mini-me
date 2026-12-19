"""Pass 55 round 16: Guidance hasTalkMemory tracks npcDoneKey and talked."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertIn("local function hasTalkMemory(s): boolean", s, p)
            b = H.section(s, "local function hasTalkMemory(s): boolean", "local function record(player: Player)")
            self.assertIn('s.npcDoneKey ~= ""', b, p)
            self.assertIn("for key, done in pairs(s.talked)", b, p)

if __name__ == "__main__":
    unittest.main()
