import unittest
from npc_pass62_helpers import talkbox


class NpcPass62Round05(unittest.TestCase):
    def test_touch_and_key_both_hold_and_old_input_pins_stay(self):
        src = talkbox()
        for needle in [
            "if isTalkHoldInput(inputType, keyCode) then talkInputDown = true end",
            "if okType and okKey and isTalkHoldInput(inputType, keyCode) then talkInputDown = false restoreHeldForRelease() end",
            "UserInputService.InputBegan:Connect(function(input)",
            "rememberTalkPress(inputType, keyCode)",
            "local isTouch = inputType == Enum.UserInputType.Touch or inputType == Enum.UserInputType.MouseButton1",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
