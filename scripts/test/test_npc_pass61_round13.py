import unittest
from npc_pass61_helpers import npctalk_raw


class NpcPass61Round13(unittest.TestCase):
    def test_prompt_route_ignores_leftover_close_event_and_marks_second_press(self):
        src = npctalk_raw()
        prompt = src[src.index("prompt.Triggered:Connect(function(player)"):]
        self.assertIn("-- Pass 61 target 3: a leftover second event from the closing press must not reopen.", prompt)
        self.assertIn("if samePressClose(player, model, now) then", prompt)
        self.assertIn("markPressClose(player, model, now)", prompt)
        self.assertIn("if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then", prompt)
        self.assertLess(prompt.index("samePressClose(player, model, now)"), prompt.index("previousAt < NpcTalk.SECOND_PRESS"))


if __name__ == "__main__":
    unittest.main()
