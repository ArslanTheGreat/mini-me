"""Pass 50 round 14: floating card shows the same face draw as the collection card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_companion_same_face_draw(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })", comp)
        self.assertIn("CardArt.RANK = RANK", art)
        draw = art[art.index("function CardArt.draw(parent, g, opts)"):art.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("local rank = RANK[rarityKey] or RANK.Rough", draw)
        self.assertIn("CardArt.faceRarityLabel", art)
        self.assertIn("girl = CardArt.liveRow(girl, rosterRow)", comp)


if __name__ == "__main__":
    unittest.main(verbosity=2)
