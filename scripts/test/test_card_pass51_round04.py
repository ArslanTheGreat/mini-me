"""Pass 51 round 04: both old and new face layers redact hidden labels under the veil."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, read, mirror, draw_src


class T(unittest.TestCase):
    def test_both_face_layers_redacted(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(src)
        for token in (
            "nameLabel.Text = CardArt.LOCKED_NAME",
            'wordLabel.Text = "?"',
            "attackLabel.Text = CardArt.LOCKED_ABILITY",
            "statLabel.Text = CardArt.LOCKED_STATS",
            "heroRarity.Text = \"?\"",
            "heroRank.Text = \"?\"",
        ):
            self.assertIn(token, draw, token)
        self.assertEqual(draw.count("heroName.Text = CardArt.LOCKED_NAME"), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
