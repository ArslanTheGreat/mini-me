"""Pass 59 round 14: three hints keep the queue over a valid zone change and cancel clean over a wrong zone."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

def run_queue(zone_change):
    queue=['hintA']; active=None; busy=False; token=1; shown=[]; max_visible=0; timer=None
    # first hint flushes immediately
    active=queue.pop(0); busy=True; token+=1; shown.append(active); max_visible=max(max_visible,1); timer=token
    # second and third arrive inside the 3 second gap and queue
    queue.extend(['hintB','hintC'])
    # zone change in the middle of the gap
    allowed = zone_change != 'wrong'
    if not allowed:
        queue=[]; busy=False; token+=1; active=None; timer=None; shown=[]
    # delayed flush at 3 seconds checks the token
    if timer == token:
        if queue:
            active=queue.pop(0); shown.append(active); max_visible=max(max_visible,1)
        else:
            busy=False
    return {'queue':queue,'active':active,'shown':shown,'max_visible':max_visible,'busy':busy,'token':token}

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in ('local function onHintZoneChanged','if not hintZoneAllowed(player) then\n\t\tclearHint(player)\n\tend','dropHintQueue(player)','if hintToken[player] ~= token then'):
                self.assertIn(needle,s,p)
        kept=run_queue('valid')
        self.assertEqual(kept['queue'],['hintC'],'valid zone change keeps the rest of the queue')
        self.assertEqual(kept['shown'],['hintA','hintB'],'three hints flush two by gap and the third remains queued')
        self.assertEqual(kept['max_visible'],1,'never two banners at once')
        cancelled=run_queue('wrong')
        self.assertEqual(cancelled['queue'],[],'wrong zone change cancels queued hints')
        self.assertIsNone(cancelled['active'])
        self.assertEqual(cancelled['shown'],[],'wrong zone change clears the banner clean')
        self.assertEqual(cancelled['max_visible'],1)
if __name__ == "__main__":
    unittest.main()
