"""Pass 43 round 13: the HG_TalkOpen attribute hides cards with pcall protection."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_talk_open_attribute_guard(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        for token in (
            "local talkOpen = nil",
            "local talkOk = pcall(function()\n\t\ttalkOpen = pg:GetAttribute(\"HG_TalkOpen\")\n\tend)",
            "if not talkOk then\n\t\treturn true\n\tend",
            'if talkOpen == true or talkOpen == 1 or talkOpen == "true" or talkOpen == "1" or talkOpen == "True" then\n\t\treturn true\n\tend',
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index('if safeShown("HG_TalkScreen", "HG_TalkBox") then'),
                        block.index("local talkOpen = nil"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
