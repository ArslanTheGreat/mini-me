"""Map pass 23 round 8: GemkinMine.bonus reads ctx.quiet and ctx.swing raw and divides by raw quality config, so a bad ctx or config errors the swing."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass23Round8(unittest.TestCase):
    def test_bonus_ctx_and_config_guards(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('if not list or type(ctx) ~= "table" then', s)
        self.assertIn('local qualityMax = if type(G.qualityMax) == "number" and G.qualityMax == G.qualityMax and G.qualityMax > 0 and G.qualityMax ~= math.huge then G.qualityMax else 20', s)
        self.assertIn('local percentDivisor = if type(G.percentDivisor) == "number" and G.percentDivisor == G.percentDivisor and G.percentDivisor > 0 and G.percentDivisor ~= math.huge then G.percentDivisor else 100', s)
        self.assertIn('type(ctx.swing) == "number" and ctx.swing == ctx.swing and (ctx.swing % 3 == 0)', s)
        self.assertIn('percent / percentDivisor', s)
