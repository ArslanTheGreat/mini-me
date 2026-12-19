"""Pass 44 round 15: the late HG_TalkOpen path also uses the normalized helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_late_talk_flag_path(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        old = 'if talkOpen == true or talkOpen == 1 or talkOpen == "true" or talkOpen == "1" or talkOpen == "True" then'
        call = "if talkFlagOpen() then\n\t\treturn true\n\tend"
        self.assertIn(old, block)
        late = block[block.index(old):]
        self.assertIn(call, late)
        self.assertIn("return false\nend", late[late.index(call):])
        self.assertGreaterEqual(block.count(call), 2, "early and late talk paths both need the helper")


if __name__ == "__main__":
    unittest.main(verbosity=2)
