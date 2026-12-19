"""Card audit pass 42 round 10: cards hide while the talk box is open and 1-3 cards clear board, portal and HUD."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import COMP, read, offsets, projected_rect, overlap, talk_box


class T(unittest.TestCase):
    def test_talk_box_hide_rule_and_placement(self) -> None:
        src = read(COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn("local function safeShown(guiName: string, childName: string): boolean", block)
        safe = block[block.index("local function safeShown(guiName: string, childName: string): boolean"):block.index('if safeShown("HG_TalkScreen", "HG_TalkBox") then')]
        self.assertIn("local ok, value = pcall(shown, guiName, childName)", safe)
        self.assertIn("if not ok then", safe)
        self.assertIn("return true", safe)
        self.assertIn("return value == true", safe)
        self.assertIn('if safeShown("HG_TalkScreen", "HG_TalkBox") then\n\t\treturn true\n\tend', block)
        self.assertLess(block.index('if shown("DeepWellGui", "Reveal") then'), block.index('if safeShown("HG_TalkScreen", "HG_TalkBox") then'))
        rows = offsets(src)
        talk_overlap = False
        for view_w, view_h in ((1280, 720), (1920, 1080)):
            rects = [projected_rect(row, view_w, view_h) for row in rows]
            board = (view_w * 0.65, view_h * 0.266, view_w * 0.755, view_h * 0.394)
            portal = (view_w * 0.10, view_h * 0.17, view_w * 0.42, view_h * 0.81)
            hud_top = view_h * 0.11
            hud_bottom = view_h * 0.88
            for i, r in enumerate(rects):
                self.assertFalse(overlap(r, board, gap=8.0), "card %d covers the board" % (i + 1))
                self.assertFalse(overlap(r, portal, gap=8.0), "card %d covers the portal" % (i + 1))
                self.assertGreater(r[1], hud_top + 4.0)
                self.assertLess(r[3], hud_bottom - 4.0)
                for j in range(i + 1, len(rects)):
                    self.assertFalse(overlap(r, rects[j], gap=4.0))
            box = talk_box(view_w, view_h)
            if any(overlap(r, box, gap=2.0) for r in rects):
                talk_overlap = True
        self.assertTrue(talk_overlap, "the talk box band needs the hide rule at 1280 x 720")


if __name__ == "__main__":
    unittest.main(verbosity=2)
