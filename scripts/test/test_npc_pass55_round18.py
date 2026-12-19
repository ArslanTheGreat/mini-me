"""Pass 55 round 18: late profile restore keeps first-step npcDoneKey when saved is empty."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertIn("local pending = s", s, p)
            b = H.section(s, "local pending = s", "else\n\t\t\tlocal kind = legacyKind(profile)")
            self.assertIn("pending.npcDoneKey", b, p)
            self.assertIn("stepIndex(pending.npcDoneKey) == s.step", b, p)
            self.assertIn("s.npcDoneKey = pending.npcDoneKey", b, p)


if __name__ == "__main__":
    unittest.main()
