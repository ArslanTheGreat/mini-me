"""Pass 51 round 06: not-met detail page redacts name ability stats and heritage."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, read, mirror, page_src


class T(unittest.TestCase):
    def test_not_met_page_redacted(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        page = page_src(src)
        for token in (
            "local met = opts.met ~= false",
            'heading.Text = "NOT MET"',
            'pillText.Text = "LOCKED"',
            'facts.Text = "HIDDEN"',
            'bondLine.Text = "LV ? - BOND ?%"',
            "bondFill.Size = UDim2.fromScale(0, 1)",
            "sentence.Text = CardArt.LOCKED_PAGE .. \" \" .. lockedZone",
        ):
            self.assertIn(token, page, token)
        lock = page.index('if not met then\n\t\theading.Text = "NOT MET"')
        self.assertLess(lock, page.index('if g.heritage and g.heritage ~= "" then'))
        self.assertIn("\t\treturn page\n\tend\n", page[lock:page.index('if g.heritage and g.heritage ~= "" then')])


if __name__ == "__main__":
    unittest.main(verbosity=2)
