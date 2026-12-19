"""Pass 55 round 20: Guidance copies match with snapshot/restore hint persistence."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        a, b = H.pair("Guidance")
        self.assertEqual(H.text(a), H.text(b))
        s = H.text(a)
        self.assertIn("Pass 55 target 4", s)
        self.assertIn("s.talked[key] = true", s)
        self.assertIn('npcDoneKey = if type(s.npcDoneKey) == "string" then s.npcDoneKey else ""', s)


if __name__ == "__main__":
    unittest.main()
