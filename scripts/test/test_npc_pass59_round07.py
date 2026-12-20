"""Pass 59 round 07: the quick press is caught on the phone touch path and the key path."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass59_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            self.assertIn('local function rememberTalkPress(inputType, keyCode): boolean',s,p)
            a=s.index('local function rememberTalkPress(inputType, keyCode): boolean')
            b=s.index('local function promptInRange',a)
            block=s[a:b]
            for needle in (
                'local isTouch = inputType == Enum.UserInputType.Touch or inputType == Enum.UserInputType.MouseButton1',
                'if not (isKey or isTouch) then',
                'pendingTalkPressAt = os.clock()',
            ):
                self.assertIn(needle,block,p)
            for needle in (
                '-- Pass 59 target 2: the same quick press is caught on the key path and the phone touch path.',
                'UserInputService.InputBegan:Connect(function(input)',
                'return input.UserInputType',
                'return input.KeyCode',
                'rememberTalkPress(inputType, keyCode)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
