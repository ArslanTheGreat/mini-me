"""Card audit pass 41 round 09: invalid detail targets clear any stale detail card and page."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_invalid_target_clears_content(self) -> None:
        src = read(CARDS)
        self.assertEqual(src.count("if detailCard then detailCard:ClearAllChildren() end"), 2)
        self.assertEqual(src.count("if detailPage then detailPage:ClearAllChildren() end"), 2)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertLess(block.index("if detailCard then detailCard:ClearAllChildren() end"),
                        block.index("detailGirlId = girl.id"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
