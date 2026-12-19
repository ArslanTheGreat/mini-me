"""Pass 55 round 06: walker turn point resumes in walk pose, not one idle frame."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass55_helpers as H


class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s = H.text(p)
            self.assertIn("animateWalk(entry, dt, entry.moving == true)", s, p)
            self.assertNotIn("animateWalk(entry, dt, false)\n\t\t\telse", s, p)


if __name__ == "__main__":
    unittest.main()
