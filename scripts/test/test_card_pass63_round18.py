"""Pass 63 round 18: both card and hero pictures call the load watcher after they are parented."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_both_pictures_watch_load(self) -> None:
        art = read(ART)
        draw = between(art, "function CardArt.draw(", "-- ---------------------------------------------------------------- the tap page")
        small = draw.index('picture.Name = "Picture"')
        root_parent = draw.index("picture.Parent = root", small)
        hero = draw.index('picture.Name = "Hero picture"')
        hero_parent = draw.index("picture.Parent = hero", hero)
        self.assertGreater(root_parent, small)
        self.assertGreater(hero_parent, hero)
        for pos in (root_parent, hero_parent):
            tail = draw[pos:pos + 260]
            self.assertIn("CardArt.watchPicture(picture)", tail)
            self.assertIn("CardArt.hasPicture(g) then", draw[:pos])

if __name__ == "__main__":
    unittest.main(verbosity=2)
