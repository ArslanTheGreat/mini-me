"""Pass 59 round 11: Guidance defines the zone check for town NPC hints."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                '-- Pass 59 target 3: a zone change keeps a valid queued hint in place and cancels clean when the',
                'local HINT_ZONE_ATTRIBUTES = { "HG_CaveArea", "HG_Zone" }',
                'local function hintZoneAllowed(player: Player): boolean',
                'local area = player:GetAttribute("HG_CaveArea")',
                'if type(area) == "string" and area ~= "" then\n\t\t\treturn false\n\t\tend',
                'local zone = player:GetAttribute("HG_Zone")',
                'if type(zone) == "string" and zone == "cavern" then\n\t\t\treturn false\n\t\tend',
                'return true',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
