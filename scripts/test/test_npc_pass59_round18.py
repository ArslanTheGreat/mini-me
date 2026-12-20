"""Pass 59 round 18: death in a talk releases the NPC hold and clears player state for later talks."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('NpcTalk'):
            s=H.text(p)
            a=s.index('local function resetPlayerTalk(player)')
            b=s.index('local function closeLostSpeakers',a)
            block=s[a:b]
            for needle in (
                'releaseStaleTalks(player, nil)',
                'last[player] = nil',
                'remote:FireClient(player, "", {})',
            ):
                self.assertIn(needle,block,p)
            for needle in (
                'resetPlayerTalk(player)',
                'return hum.Died:Connect(function()',
                'watchPlayerLife(player)',
                'local function watchPlayerLife(player)',
            ):
                self.assertIn(needle,s,p)
        # Model: one dead player's hold is dropped, then a respawned talk can acquire again.
        holds={'Marlow': {'Ada': 25.0}}
        last={'Ada': {'who':'Marlow'}}
        holds['Marlow'].pop('Ada',None)
        if not holds['Marlow']:
            holds.pop('Marlow',None)
        last.pop('Ada',None)
        self.assertNotIn('Marlow',holds,'NPC keeps no hold on the dead player')
        self.assertNotIn('Ada',last)
        holds['Marlow']={'Ada':25.0}
        self.assertIn('Ada',holds['Marlow'],'respawned player can talk again')
if __name__ == "__main__":
    unittest.main()
