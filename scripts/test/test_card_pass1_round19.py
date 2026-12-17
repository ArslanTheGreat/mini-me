"""Pass 1 round 19: art ids must be finite, whole and positive before they are used.

A bad uploaded id (nil, 0, negative, fractional, NaN, infinity) becomes 0, so the card draws her
fallback face instead of an empty or broken picture. artId rejects a non-table girl; usesArt and
hasPicture read the cleaned id.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round19(unittest.TestCase):
    def test_clean_art_id_rejects_bad_values(self) -> None:
        body = src()
        block = body[body.index("local function cleanArtId(value)"):body.index("function CardArt.artId(g)")]
        self.assertIn("local id = tonumber(value)", block)
        self.assertIn("if not id or id ~= id or id == math.huge or id == -math.huge or id <= 0 or math.floor(id) ~= id then",
                      block)
        self.assertIn("return 0", block)
        self.assertIn("return id", block)

    def test_art_id_and_picture_check_use_the_clean_id(self) -> None:
        body = src()
        art = body[body.index("function CardArt.artId(g)"):body.index("function CardArt.usesArt(g)")]
        self.assertIn('if type(g) ~= "table" then\n\t\treturn 0\n\tend', art)
        self.assertIn("return cleanArtId(CardArt.ART[g.id])", art)
        uses = body[body.index("function CardArt.usesArt(g)"):body.index("-- Pass 114")]
        self.assertIn("return CardArt.artId(g) ~= 0", uses)
        picture = body[body.index("function CardArt.hasPicture(g)"):body.index("-- true when her painted card is finished")]
        self.assertIn("return CardArt.artId(g) ~= 0", picture)
        self.assertNotIn("return g ~= nil and CardArt.artId(g) ~= 0", body)

    def test_all_uploaded_ids_stay_in_the_table_and_map_copy_matches(self) -> None:
        body = src()
        self.assertEqual(body.count("CardArt.ART = {"), 1)
        self.assertIn("CardArt.PENDING = {", body)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
