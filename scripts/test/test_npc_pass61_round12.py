import unittest
from npc_pass61_helpers import npctalk_raw


class NpcPass61Round12(unittest.TestCase):
    def test_click_route_ignores_leftover_close_event_and_marks_second_press(self):
        src = npctalk_raw()
        click = src[src.index("local function clickSpeak"):src.index("local function attachClick")]
        self.assertIn("-- Pass 61 target 3: a leftover second event from the closing press must not reopen.", click)
        self.assertIn("if samePressClose(player, model, now) then\n\t\treturn\n\tend", click)
        self.assertIn("markPressClose(player, model, now)", click)
        self.assertIn("if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then", click)
        self.assertLess(click.index("samePressClose(player, model, now)"), click.index("previousAt < NpcTalk.SECOND_PRESS"))


if __name__ == "__main__":
    unittest.main()
