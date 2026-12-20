"""Pass 59 round 15: GuidanceHud still has one banner and one busy gate through zone clears."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        # The server zone handler is the pass 59 change; this check proves the client cannot show two banners.
        for p in H.pair('Guidance'):
            self.assertIn('local function onHintZoneChanged',H.text(p),p)
        for p in H.pair('GuidanceHud'):
            s=H.text(p)
            self.assertEqual(s.count('local hintBanner = Instance.new("TextLabel")'),1,p)
            self.assertEqual(s.count('hintBanner.Name = "HintBanner"'),1,p)
            self.assertEqual(s.count('hintBanner.Visible = true'),1,p)
            for needle in (
                'local hintQueue: { string } = {}',
                'local hintBusy = false',
                'if hintBusy or #hintQueue == 0 then\n\t\treturn\n\tend',
                'if hintBusy and hintBanner.Text == text then\n\t\treturn\n\tend',
                'local function clearHints()',
                'hintBanner.Visible = false',
                'if hintSerial ~= serial then\n\t\t\treturn\n\t\tend',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
