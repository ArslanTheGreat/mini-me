"""Pass 55 round 19: record saves first-hint memory at once on late profile."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("Guidance"):
            s = H.text(p)
            self.assertIn("local profile, Save = profileOf(player)", s, p)
            self.assertIn("(hasProgress(s) or hasTalkMemory(s))", s, p)
            b = H.section(s, "if type(profile) == \"table\" and (hasProgress(s) or hasTalkMemory(s)) then", "pcall(function()\n\t\t\tif setPromptsNow then")
            self.assertIn("Save.save(player)", b, p)


if __name__ == "__main__":
    unittest.main()
