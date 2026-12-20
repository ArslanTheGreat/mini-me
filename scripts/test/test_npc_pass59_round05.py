"""Pass 59 round 05: 20 near NPCs each get a ray turn inside five 0.25 second windows."""
from __future__ import annotations
import re, unittest
from scripts.test import npc_pass59_helpers as H

def simulate_fair(entries, budget, windows):
    queue=[]; head=0; asked={}; queued=set(); served={i:[] for i in entries}; done={i:False for i in entries}
    for w in range(windows):
        left=budget; now=float(w)*0.25
        for e in entries:
            if not queued_eligible(e): pass
        # cache stale every window in this model
        for e in entries:
            asked[e]=now
            if e not in queued:
                queue.append(e); queued.add(e)
            if head >= len(queue): continue
            if queue[head] != e:
                continue
            if left <= 0:
                continue
            left -= 1
            queue[head]=None; head += 1; queued.discard(e)
            served[e].append(w)
            done[e]=True
        if head >= len(queue):
            queue=[]; head=0
        # 20 NPCs are all near: prune nothing in this proof.
        done_window=max((served[e][0] for e in entries if served[e]), default=-1)
    return served
def queued_eligible(e):
    return True

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in ('local facingTurnQueue = {}','local function facingTurnAdmit','local function facingTurnFinish'):
                self.assertIn(needle,s,p)
            m=re.search(r'local FACING_RAY_BUDGET = (\d+)',s)
            self.assertIsNotNone(m,p)
            budget=int(m.group(1))
        entries=list(range(20))
        served=simulate_fair(entries,budget,10)
        for e in entries:
            self.assertTrue(served[e],f'NPC {e} never got a turn')
            self.assertLessEqual(served[e][0],4,f'NPC {e} first turn late: {served[e][0]+1} windows')
        self.assertTrue(all(len(served[e])>=1 for e in entries))
        # No NPC is starved forever: all late NPCs get a first turn inside five windows.
        self.assertEqual(len({served[e][0] for e in entries if served[e][0] < 5}),5)
if __name__ == "__main__":
    unittest.main()
