import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round10(unittest.TestCase):
    def test_cooldown_expiry_out_of_range_never_holds_prompt(self):
        src = talkbox()
        clear = src.index("pendingTalkPressAt = 0 return false")
        hold = src.index("pendingTalkPressAt = 0 prompt:InputHoldBegin()")
        self.assertGreater(hold, clear)
        self.assertIn("local function applyPendingTalkPress(prompt)", src)
        self.assertIn("if pendingTalkPressAt > 0 and restoredPrompt == nil and not otherKeyCooling() then pendingTalkPressAt = 0 end", src)


if __name__ == "__main__":
    unittest.main()
