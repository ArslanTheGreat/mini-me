import unittest
from npc_pass62_helpers import talkbox


class NpcPass62Round03(unittest.TestCase):
    def test_release_restore_guards_and_reset(self):
        src = talkbox()
        for needle in [
            "local function restoreHeldForRelease()",
            "if talkInputDown then return end",
            "and promptInRange(prompt) and not talkPromptGateBlocked and not otherKeyCooling() and prompt.Enabled == false then",
            "talkInputDown = false heldForRelease = {}",
            "-- Pass 62 target 1: once the key is up, the prompt can come back in range.",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
