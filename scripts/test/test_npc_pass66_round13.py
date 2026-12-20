import unittest
from npc_pass66_helpers import guidance_queue_after_page, guidancehud, talkbox


class NpcPass66Round13(unittest.TestCase):
    def test_target3_long_card_page_queues_three_hints_one_at_a_time(self):
        # Target 3 already correct after pass 65; read-only GuidanceHud is unchanged.
        self.assertIn("Pass 66 target 1", talkbox())
        src = guidancehud()
        for needle in [
            "local function cardPageOpen()",
            "local function hintsBlockedNow()",
            "local function showNextHint()",
            "Pass 65 target 3",
            "if hintsBlockedNow() then return end",
            "if cardPageOpen() then hideGuide = true end",
            "if not hideGuide then showNextHint() end",
        ]:
            self.assertIn(needle, src)
        before, shown, snapshots = guidance_queue_after_page(["hint one", "hint two", "hint three"], 12)
        self.assertEqual(before["shown"], [])
        self.assertEqual(before["queue"], ["hint one", "hint two", "hint three"])
        self.assertFalse(before["banner"])
        self.assertEqual(shown, ["hint one", "hint two", "hint three"])
        self.assertEqual(snapshots[0], (["hint one"], ["hint two", "hint three"], True))
        self.assertEqual(snapshots[1], (["hint one", "hint two"], ["hint three"], True))
        self.assertEqual(snapshots[2], (["hint one", "hint two", "hint three"], [], True))


if __name__ == "__main__":
    unittest.main()
