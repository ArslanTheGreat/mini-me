import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round09(unittest.TestCase):
    def test_no_restored_prompt_drops_pending_press(self):
        src = talkbox()
        self.assertIn("if restoredPrompt then applyPendingTalkPress(restoredPrompt) end -- Pass 60 target 2: no prompt came back in range, so drop the held press clean. if pendingTalkPressAt > 0 and restoredPrompt == nil and not otherKeyCooling() then pendingTalkPressAt = 0 end", src)


if __name__ == "__main__":
    unittest.main()
