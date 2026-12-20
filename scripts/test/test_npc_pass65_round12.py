import unittest
from npc_pass65_helpers import guidance_before_close, guidancehud, attrs_for, publish_rect


class NpcPass65Round12(unittest.TestCase):
    def test_show_next_hint_waits_while_card_page_is_open(self):
        src = guidancehud()
        for needle in [
            "-- Pass 65 target 3: while the card page is open hints wait in the queue; no banner is drawn under it.",
            "if hintsBlockedNow() then return end",
            "if hintBusy or #hintQueue == 0 then return end",
        ]:
            self.assertIn(needle, src)
        state = guidance_before_close(["hint one", "hint two"], attrs_for(True, False, True, publish_rect(320)))
        self.assertEqual(state["shown"], [])
        self.assertEqual(state["queue"], ["hint one", "hint two"])
        self.assertFalse(state["active"])


if __name__ == "__main__":
    unittest.main()
