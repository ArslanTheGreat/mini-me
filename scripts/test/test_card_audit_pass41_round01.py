"""Card audit pass 41 round 01: offset fallback and 1-3 card non-overlap guard."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read, offsets, projected_rect, overlap


class T(unittest.TestCase):
    def test_offset_fallback(self) -> None:
        src = read(COMP)
        self.assertIn("local MAX_CARDS = 3", src)
        block = src[src.index("local function offsetFor(index)"):src.index("local function rebuildCards()")]
        for token in (
            "local i = tonumber(index)",
            "if not i or i ~= i or i == math.huge or i == -math.huge then",
            "\t\ti = 1",
            "i = math.max(1, math.min(MAX_CARDS, math.floor(i)))",
            "return OFFSETS[i] or OFFSETS[1]",
        ):
            self.assertIn(token, block, token)
        self.assertIn("local target = r.CFrame * offsetFor(i)", src)
        self.assertNotIn("(OFFSETS[i] or OFFSETS[1])", src)

    def test_one_to_three_cards_do_not_overlap(self) -> None:
        rows = offsets(read(COMP))
        for count in (1, 2, 3):
            for view_w, view_h in ((1280, 720), (1920, 863)):
                for depth in (20.0, 35.0):
                    rects = [projected_rect(rows[i], view_w, view_h, depth, 4.048) for i in range(count)]
                    for i in range(count):
                        for j in range(i + 1, count):
                            self.assertFalse(overlap(rects[i], rects[j], gap=4.0),
                                             "cards %d and %d overlap at count %d" % (i + 1, j + 1, count))
                        self.assertGreaterEqual(rects[i][0], 12.0)
                        self.assertLessEqual(rects[i][2], view_w - 12.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
