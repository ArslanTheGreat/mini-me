"""Pass 43 round 10: reveal-screen checks run through a pcall guard before the legacy shown calls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_safe_reveal_guard(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn("local function safeReveal(guiName: string, childName: string): boolean", block)
        guard = block[block.index("local function safeReveal"):block.index("local function shown")]
        self.assertIn("local ok, value = pcall(function()", guard)
        self.assertIn("if not ok then\n\t\t\treturn true\n\t\tend", guard)
        self.assertIn("return value == true", guard)
        call = 'if safeReveal("VillageReveal", "Card") or safeReveal("GirlCards", "Reveal") or safeReveal("DeepWellGui", "Reveal") then'
        self.assertIn(call, block)
        self.assertLess(block.index(call), block.index('if shown("VillageReveal", "Card") then'))
        self.assertLess(block.index('if shown("DeepWellGui", "Reveal") then'), block.index('if safeShown("HG_TalkScreen", "HG_TalkBox") then'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
