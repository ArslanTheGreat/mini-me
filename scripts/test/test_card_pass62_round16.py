"""Pass 62 round 16: a locked detail page neutralises rank colour and keeps only NOT MET, LOCKED, the zone and HIDDEN."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_locked_page_only_lock_look(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        block = locked_page_src(src)
        for token in ('heading.Text = "NOT MET"', 'pillText.Text = "LOCKED"', "sentence.Text = lockedZone", 'facts.Text = "HIDDEN"', 'bondLine.Text = "LV ? - BOND ?%"', "bondFill.Size = UDim2.fromScale(0, 1)", "band.BackgroundColor3 = FRAME_RIM", "pageBandCap.BackgroundColor3 = FRAME_RIM", "pageBandFoot.BackgroundColor3 = FRAME_RIM", "pageTitleAccent.BackgroundColor3 = FRAME_RIM", "pageTitleStrap.BackgroundColor3 = FRAME_RIM", "pageTitleBand.BackgroundColor3 = FRAME_RIM", "pagePillLead.BackgroundColor3 = FRAME_RIM", "pillEdge.Color = FRAME_RIM", "pageRankEdge.Color = FRAME_RIM", 'pageRankText.Text = "?"', "pageRankText.TextColor3 = PAPER", "sentenceAccent.BackgroundColor3 = FRAME_RIM", "facts.TextColor3 = PAPER"):
            self.assertIn(token, block, token)
        self.assertNotIn("g.name", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
