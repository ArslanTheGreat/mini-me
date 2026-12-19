"""Pass 52 round 07: the locked detail redacts the hidden girl and shows only NOT MET plus the zone hint."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_locked_detail_redaction(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        page = page_src(art)
        for token in (
            "local met = opts.met ~= false",
            'heading.Text = "NOT MET"',
            'pillText.Text = "LOCKED"',
            'facts.Text = "HIDDEN"',
            'bondLine.Text = "LV ? - BOND ?%"',
            "bondFill.Size = UDim2.fromScale(0, 1)",
            "sentence.Text = lockedZone",
        ):
            self.assertIn(token, page, token)
        lock = page.index('if not met then\n\t\theading.Text = "NOT MET"')
        self.assertIn("\t\treturn page\n\tend\n", page[lock:page.index('if g.heritage ~= nil')])
        self.assertTrue(detail_sentence_ok(art))


if __name__ == "__main__":
    unittest.main(verbosity=2)
