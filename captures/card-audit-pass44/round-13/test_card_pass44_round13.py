"""Pass 44 round 13: HG_TalkOpen is checked early through a normalized pcall helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_talk_flag_open_helper(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn("local function talkFlagOpen(): boolean", block)
        helper = block[block.index("local function talkFlagOpen(): boolean"):block.index("if talkFlagOpen() then")]
        for token in (
            "local ok, value = pcall(function()\n\t\t\treturn pg:GetAttribute(\"HG_TalkOpen\")\n\t\tend)",
            "if not ok then\n\t\t\treturn true\n\t\tend",
            "local low = string.lower(string.match(value, \"^%s*(.-)%s*$\") or \"\")",
            "return low == \"true\" or low == \"1\"",
        ):
            self.assertIn(token, helper, token)
        call = "if talkFlagOpen() then\n\t\treturn true\n\tend"
        self.assertIn(call, block)
        self.assertLess(block.index(call), block.index("local function safeReveal"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
