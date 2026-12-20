"""Pass 57 round 19: People facing ray guards bad vectors and raycast errors."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                'if not finite(dir.X) or not finite(dir.Y) or not finite(dir.Z) or dir.Magnitude < 0.05 then',
                'local ok, blocked = pcall(function()',
                'if ok then',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
