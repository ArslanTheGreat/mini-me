"""Pass 46 round 15: the face image fills the top half in Crop mode without stretching."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_face_image_crop_no_stretch(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceImageOk = faceImageOk", art)
        helper = art[art.index("local function faceImageOk()"):art.index("CardArt.faceImageOk = faceImageOk")]
        for token in ("CardArt.HERO", "CardArt.DATA", "ScaleType.Crop", "hero.h", "2"):
            self.assertIn(token, helper, token)
        draw = art[art.index("function CardArt.draw("):art.index("-- ---------------------------------------------------------------- the tap page")]
        hero = draw[draw.index('picture.Name = "Hero picture"'):draw.index('picture.Parent = hero')]
        self.assertIn("picture.Size = UDim2.fromScale(1, 1.08)", hero)
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", hero)
        self.assertIn("picture.Image = CardArt.artImage(g)", hero)
        self.assertIn('picture:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))', hero)
        self.assertNotIn("Enum.ScaleType.Stretch", art)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
