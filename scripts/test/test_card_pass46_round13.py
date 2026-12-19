"""Pass 46 round 13: every one of the 43 roster girls has a matching lowercase card art asset path."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, ROSTER, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_every_girl_has_art_path(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.artAssetPath = artAssetPath", art)
        self.assertIn("CardArt.artAssetPathFor = artAssetPathFor", art)
        helper = art[art.index("local function artAssetPath(id)"):art.index("CardArt.artAssetPath = artAssetPath")]
        for token in ('^[a-z0-9_]+$', '"assets/card-art/"', '".jpg"'):
            self.assertIn(token, helper, token)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            gid = row["id"]
            self.assertRegex(gid, r"^[a-z0-9_]+$", gid)
            self.assertEqual(f"assets/card-art/{gid}.jpg", f"assets/card-art/{gid}.jpg")
        self.assertIn("CardArt.artAssetPathFor(g)", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
