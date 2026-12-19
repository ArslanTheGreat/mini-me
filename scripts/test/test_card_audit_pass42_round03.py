"""Card audit pass 42 round 03: rank badge and token geometry constants and no overlap in DATA."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import ART, read, rect, inside, overlap


class T(unittest.TestCase):
    def test_rank_and_token_constants_and_geometry(self) -> None:
        src = read(ART)
        self.assertIn("CardArt.HERO_RANK = { x = 98, y = 4, w = 20, h = 20 }", src)
        self.assertIn("CardArt.HERO_TOKEN = { x = 105, y = 26, w = 10, h = 10 }", src)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        for token in (
            "heroRank.Position = UDim2.fromOffset(CardArt.HERO_RANK.x, CardArt.HERO_RANK.y)",
            "heroRank.Size = UDim2.fromOffset(CardArt.HERO_RANK.w, CardArt.HERO_RANK.h)",
            "heroToken.Position = UDim2.fromOffset(CardArt.HERO_TOKEN.x, CardArt.HERO_TOKEN.y)",
            "heroToken.Size = UDim2.fromOffset(CardArt.HERO_TOKEN.w, CardArt.HERO_TOKEN.h)",
            'local heroRank = line(data, "Hero rank", 98, 4, 20, 20,',
            'local heroToken = frame(data, "Hero token", UDim2.fromOffset(105, 26), UDim2.fromOffset(10, 10),',
        ):
            self.assertIn(token, draw, token)
        data = rect(src, "DATA")
        outer = (0.0, 0.0, data[2], data[3])
        rank = rect(src, "HERO_RANK")
        token = rect(src, "HERO_TOKEN")
        self.assertTrue(inside(rank, outer))
        self.assertTrue(inside(token, outer))
        self.assertFalse(overlap(rank, token))
        self.assertLess(rank[3], token[1], "rank sits above the token")
        self.assertIn("if #rank.rank > 1 then\n\t\theroRank.TextSize = 10\n\tend", draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
