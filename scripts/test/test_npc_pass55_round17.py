"""Pass 55 round 17: late profile restore keeps talked entries earned while loading."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertIn("local pending = s", s, p)
            b = H.section(s, "if hasSavedGuide(profile) then", "else\n\t\t\tlocal kind = legacyKind(profile)")
            self.assertIn("for key, done in pairs(pending.talked)", b, p)
            self.assertIn("s.talked[key] = true", b, p)


if __name__ == "__main__":
    unittest.main()
