"""Pass 59 round 17: life watchers attach on join and existing players and disconnect on leave."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('NpcTalk'):
            s=H.text(p)
            for needle in (
                'resetPlayerTalk(player)\n\t\t\t\t\t-- Pass 59 target 4: death and respawn drop the hold and allow a new talk.\n\t\t\t\t\twatchPlayerLife(player)',
                'for _, player in ipairs(Players:GetPlayers()) do\n\t\t\t\twatchPlayerLife(player)',
                'local links = playerLifeLinks[player]',
                'playerLifeLinks[player] = nil',
                'if link and type(link.Disconnect) == "function" then',
            ):
                self.assertIn(needle,s,p)
            self.assertGreaterEqual(s.count('watchPlayerLife(player)'),2,p)
if __name__ == "__main__":
    unittest.main()
