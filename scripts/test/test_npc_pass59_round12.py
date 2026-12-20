"""Pass 59 round 12: onHintZoneChanged cancels only when the new zone makes hints wrong."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            self.assertIn('local function onHintZoneChanged(player: Player)',s,p)
            a=s.index('local function onHintZoneChanged(player: Player)')
            b=s.index('local function watchHintZone(player: Player)',a)
            block=s[a:b]
            for needle in (
                'if typeof(player) ~= "Instance" then\n\t\treturn\n\tend',
                'if not hintZoneAllowed(player) then\n\t\tclearHint(player)\n\tend',
            ):
                self.assertIn(needle,block,p)
            self.assertEqual(block.count('clearHint(player)'),1,p)
            c=s.index('local function watchHintZone(player: Player)')
            watch=s[c:c+320]
            for needle in (
                'for _, attribute in ipairs(HINT_ZONE_ATTRIBUTES) do',
                'player:GetAttributeChangedSignal(attribute):Connect(function()',
                'onHintZoneChanged(player)',
            ):
                self.assertIn(needle,watch,p)
if __name__ == "__main__":
    unittest.main()
