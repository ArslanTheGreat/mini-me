"""Map pass 20 round 19: GirlCardsClient drawEdge does not cap an infinite viewport height."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GirlCardsClient.luau"
MAP = ROOT / "projects/hidden-gems/Client/GirlCardsClient.luau"
class MapPass20Round19(unittest.TestCase):
    def test_infinite_height_falls_back(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            draw = s[s.index("local function drawEdge()"):s.index("-- ---------------------------------------------------------------- the collection page")]
            self.assertIn("if math.abs(viewH) == math.huge then", draw)
            self.assertIn("viewH = 480", draw)
            self.assertLess(draw.index("if viewH ~= viewH or viewH < 1 then"), draw.index("if math.abs(viewH) == math.huge then"))
            self.assertLess(draw.index("if math.abs(viewH) == math.huge then"), draw.index("local fitSlots ="))
