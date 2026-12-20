import unittest
from npc_pass65_helpers import guidance_after_close, guidance_before_close, guidancehud, attrs_for, publish_rect


class NpcPass65Round13(unittest.TestCase):
    def test_hints_queue_with_page_open_and_first_shows_after_close(self):
        before = guidance_before_close(["first", "second", "third"], attrs_for(True, False, True, publish_rect(320)))
        self.assertEqual(before["queue"], ["first", "second", "third"])
        self.assertEqual(before["shown"], [])
        self.assertFalse(before["active"])
        shown, snapshots = guidance_after_close(["first", "second", "third"])
        self.assertEqual(shown, ["first", "second", "third"])
        self.assertEqual(snapshots[0], (["first"], ["second", "third"], True))
        src = guidancehud()
        self.assertIn("Pass 65 target 3", src)
        self.assertIn("if hintsBlockedNow() then return end", src)


if __name__ == "__main__":
    unittest.main()
