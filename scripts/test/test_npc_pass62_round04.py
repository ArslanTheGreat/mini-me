import unittest
from npc_pass62_helpers import hold_cycle, talkbox


class NpcPass62Round04(unittest.TestCase):
    def test_held_key_opens_once_and_does_not_loop(self):
        opens, closes, enabled, cleared = hold_cycle(120, held=True, released=False)
        self.assertEqual((opens, closes, enabled, cleared), (1, 0, False, False))
        opens, closes, enabled, cleared = hold_cycle(1, held=True, released=True)
        self.assertEqual((opens, closes, enabled, cleared), (1, 0, True, True))
        src = talkbox()
        self.assertIn("holdTalkPrompt(prompt)", src)
        self.assertIn("restoreHeldForRelease()", src)


if __name__ == "__main__":
    unittest.main()
