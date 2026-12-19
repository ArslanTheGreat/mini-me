"""Pass 61 round 16: openPage closes TalkBox through its own guarded hide call."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_close_talk_prompt_helper(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        helper = talk_close_src(src)
        for token in ("local function closeTalkPrompt(): boolean", "require(script.Parent:WaitForChild(\"TalkBox\", 0.5))", "if not ok or type(talkBox) ~= \"table\" or type(talkBox.hide) ~= \"function\" then", "local hid = pcall(talkBox.hide)", "return hid", "return false"):
            self.assertIn(token, helper, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
