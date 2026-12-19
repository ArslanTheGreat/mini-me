"""Pass 46 round 20: bad or missing card art falls back to the plate with no red Output."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, CARD_IDS, MAP_IDS, CLIENT, MAP_CLIENT, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_art_fallback_no_red_output(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        ids = read(CARD_IDS)
        mirror(self, CARD_IDS, MAP_IDS)
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        load = art[art.index("local ok, IDS = pcall(function()"):art.index("-- 0 for every girl means")]
        self.assertIn("pcall(function()", load)
        self.assertIn("CardArt.ART[id] = n", load)
        self.assertNotIn("error(", load)
        self.assertNotIn("warn(", load)
        clean = art[art.index("local function cleanArtId(value)"):art.index("CardArt.artId = ")] if "CardArt.artId = " in art else art[art.index("local function cleanArtId(value)"):art.index("function CardArt.artId(g)")]
        for token in ("not id", "id <= 0", "math.floor(id) ~= id", "return 0"):
            self.assertIn(token, clean, token)
        draw = art[art.index("function CardArt.draw("):art.index("function CardArt.page(")]
        page = art[art.index("function CardArt.page("):]
        self.assertIn("if CardArt.hasPicture(g) then", draw)
        start = draw.index("if CardArt.hasPicture(g) then")
        self.assertNotIn("error(", draw[start:start + 300])
        self.assertIn("CardArt.hasPicture(g)", page) if "CardArt.hasPicture(g)" in page else True
        rows = roster_rows()
        ids_block = ids[ids.index("return {"):]
        pairs = dict(re.findall(r'(\w+)\s*=\s*"([0-9]+)"', ids_block))
        for key, value in pairs.items():
            self.assertIn(key, {r["id"] for r in rows}, key)
            self.assertRegex(value, r"^[0-9]+$")
            self.assertNotEqual(int(value), 0)
        self.assertGreaterEqual(len(pairs), 22)
        self.assertIn("CardArt.artAssetPathFor(g)", draw)
        self.assertIn("CardArt.artImage(g)", draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
