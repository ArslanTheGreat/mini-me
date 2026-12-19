"""Pass 62 round 15: a locked card hides the portrait art and shows only the lock placeholders."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_locked_face_no_art_no_name(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        block = locked_face_src(src)
        for token in ('nameLabel.Text = CardArt.LOCKED_NAME', 'heroName.Text = CardArt.LOCKED_NAME', 'heroRarity.Text = "?"', 'heroRank.Text = "?"', 'heroAbility.Text = CardArt.LOCKED_ABILITY', 'heroStats.Text = CardArt.LOCKED_STATS', "hero.Visible = false", "hero.BackgroundColor3 = FRAME", "heroToken.Visible = false", "dataTop.BackgroundColor3 = FRAME_RIM", "heroRarity.TextColor3 = PAPER", "heroRank.TextColor3 = PAPER", "heroRankEdge.Color = FRAME_RIM"):
            self.assertIn(token, block, token)
        self.assertLess(block.index("heroName.Text = CardArt.LOCKED_NAME"), block.index("hero.Visible = false"))
        self.assertNotIn("Locked art", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
