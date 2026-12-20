import unittest
from npc_pass62_helpers import PAIRS, read, talkbox


class NpcPass62Round01(unittest.TestCase):
    def test_hold_input_state_and_connections(self):
        src = talkbox()
        for needle in [
            "-- Pass 62 target 1: while E or touch is held, a talk prompt opens once and stays off until release.",
            "local talkInputDown = false",
            "local heldForRelease = {}",
            "local function isTalkHoldInput(inputType, keyCode): boolean",
            "UserInputService.InputEnded:Connect(function(input)",
            "local okTalkInputEnd = pcall(function()",
        ]:
            self.assertIn(needle, src)
        self.assertEqual(read(PAIRS["TalkBox.luau"][0]), read(PAIRS["TalkBox.luau"][1]))


if __name__ == "__main__":
    unittest.main()
