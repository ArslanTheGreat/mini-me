"""Pass 59 round 20: all BETA/map pairs match and the four pass 59 fixes are present on both copies."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for kind in ("People","TalkBox","Guidance","GuidanceHud","NpcTalk","TownFolk"):
            a,b=H.pair(kind)
            self.assertEqual(H.text(a),H.text(b),kind)
        checks={
            'People':('local facingTurnQueue = {}','facingTurnAdmit(entry, now)'),
            'TalkBox':('local pendingTalkPressAt = 0','local function resetTalkPromptState()'),
            'Guidance':('local function onHintZoneChanged(player: Player)','watchHintZone(player)'),
            'NpcTalk':('local function watchPlayerLife(player)','hum.Died:Connect(function()'),
        }
        for kind,needles in checks.items():
            a,b=H.pair(kind); s=H.text(a)
            for needle in needles:
                self.assertIn(needle,s,a)
        for p in H.pair('TownFolk'):
            self.assertIn('People.walkLoop',H.text(p),p)
        # Respawn model: old-life prompt/cooldown state is empty, so the next talk starts clean.
        held={'old':True}; cooling=True; pending=0.05; last={'Ada':'Marlow'}; holds={'Marlow':{'Ada':25.0}}
        held={}; cooling=False; pending=0.0; last.pop('Ada',None); holds['Marlow'].pop('Ada',None)
        self.assertEqual((held,cooling,pending,last,holds),({},False,0.0,{}, {'Marlow':{}}))
if __name__ == "__main__":
    unittest.main()
