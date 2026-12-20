"""Pass 58 round 07: clear bumps hintSerial so the old banner timer cannot show a ghost."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            self.assertIn('local function clearHints()',s,p)
            a=s.index('local function clearHints()')
            b=s.index('local function showNextHint()',a)
            clear=s[a:b]
            self.assertIn('hintSerial += 1',clear,p)
            self.assertIn('if hintSerial ~= serial then',s,p)
            self.assertIn('hintBanner.Visible = false',clear,p)
            self.assertIn('hintBusy = false',clear,p)
if __name__ == "__main__":
    unittest.main()
