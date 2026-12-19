"""Pass 52 round 08: the not-met page branch touches only g.zoneName, no hidden fields or placeholders."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_not_met_branch_leaks_nothing(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        page = page_src(art)
        start = page.index('if not met then\n\t\theading.Text = "NOT MET"')
        end = page.index('if g.heritage ~= nil', start)
        block = page[start:end]
        for banned in ("g.name", "g.ability", "g.family", "g.rarity", "g.role", "g.heritage", "g.bond", "g.level", "description", "ability"):
            self.assertNotIn(banned, block, banned)
        self.assertIn("g.zoneName", block)
        self.assertIn("sentence.Text = lockedZone", block)
        self.assertTrue(detail_sentence_ok(art))


if __name__ == "__main__":
    unittest.main(verbosity=2)
