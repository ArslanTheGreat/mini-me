import unittest
from npc_pass65_helpers import guidance_after_close, guidancehud


class NpcPass65Round14(unittest.TestCase):
    def test_render_stepped_shows_queued_hint_when_card_page_closes(self):
        src = guidancehud()
        for needle in [
            "-- Pass 65 target 3: when the card page closes, queued hints show one at a time.",
            "if not hideGuide then showNextHint() end",
        ]:
            self.assertIn(needle, src)
        shown, snapshots = guidance_after_close(["after close"])
        self.assertEqual(shown, ["after close"])
        self.assertEqual(len(snapshots), 2)


if __name__ == "__main__":
    unittest.main()
