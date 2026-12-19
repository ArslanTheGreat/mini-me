"""Pass 52 round 04: face and locked detail clean the zone hint the same way and show the same text."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, draw_src, page_src, detail_sentence_ok


class T(unittest.TestCase):
    def test_face_and_detail_hint_parity(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        draw = draw_src(art)
        page = page_src(art)
        for token in (
            'local zoneName = type(g.zoneName) == "string" and g.zoneName or ""',
            'zoneName = string.gsub(zoneName, "%c+", " ")',
            'if not string.find(zoneName, "%S") then\n\t\tzoneName = "?"',
            "Enum.Font.BuilderSans, PAPER, zoneName, true",
        ):
            self.assertIn(token, draw, token)
        for token in (
            'local lockedZone = type(g.zoneName) == "string" and string.gsub(g.zoneName, "%c+", " ") or ""',
            'if not string.find(lockedZone, "%S") then\n\t\t\tlockedZone = "?"',
            "sentence.Text = lockedZone",
        ):
            self.assertIn(token, page, token)
        self.assertTrue(detail_sentence_ok(art))


if __name__ == "__main__":
    unittest.main(verbosity=2)
