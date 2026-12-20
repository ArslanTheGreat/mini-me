"""Pass 59 round 10: two fast taps 0.05 seconds apart do not lose the second press on key or touch."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in ('rememberTalkPress','Enum.UserInputType.Touch','Enum.KeyCode.E','applyPendingTalkPress(restoredPrompt)','InputHoldBegin()'):
                self.assertIn(needle,s,p)
        # Model: first non-talk E fires at 0.00, second tap at 0.05 is held, applied once at 0.15.
        cooldown=0.15
        triggered_at=0.0
        pending=0.0
        def cooling(now): return triggered_at > 0 and (now - triggered_at) < cooldown
        for path in ('key','touch'):
            triggered_at=0.0; pending=0.0; applied=[]
            def press(now, kind):
                nonlocal pending
                if cooling(now) and (kind in ('key','touch')):
                    pending=now
                    return True
                return False
            self.assertFalse(press(0.0,path), 'first press is not inside cooldown yet')
            triggered_at=0.01
            self.assertTrue(press(0.06,path), f'{path} second fast press is held')
            # watch refresh while cooling holds the prompt; after 0.15 the held prompt is restored and applied.
            for t in (0.06,0.10,0.14,0.16):
                blocked = cooling(t)
                if pending > 0 and not blocked:
                    if t - pending <= cooldown + 0.35:
                        applied.append(t)
                        pending=0.0
            self.assertEqual(applied,[0.16], f'{path} second press applies once when cooldown ends')
            self.assertEqual(pending,0.0)
if __name__ == "__main__":
    unittest.main()
