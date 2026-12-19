"""Pass 51 round 02: fresh not-met card face hides name ability and stats labels."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, read, mirror, draw_src


class T(unittest.TestCase):
    def test_not_met_face_redaction(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(src)
        for token in ("CardArt.LOCKED_NAME", "CardArt.LOCKED_ABILITY", "CardArt.LOCKED_STATS"):
            self.assertIn(token, src, token)
        self.assertIn("heroName.Text = CardArt.LOCKED_NAME", draw)
        self.assertIn("heroAbility.Text = CardArt.LOCKED_ABILITY", draw)
        self.assertIn("heroStats.Text = CardArt.LOCKED_STATS", draw)
        self.assertIn("if not met then", draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
