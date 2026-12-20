"""Pass 57 round 18: People facing ray keeps clear line turning and blocks hits."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                'local hit = workspace:Raycast(from, dir, params)',
                'return hit ~= nil',
                'if ok then\n\t\treturn blocked == true',
                'return true',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
