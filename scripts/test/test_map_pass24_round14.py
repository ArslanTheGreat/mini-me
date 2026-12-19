"""Map pass 24 round 14: GemkinMine.swing reads raw G.tierReference, G.luckK and ctx.worked, so a missing config or non-table ctx errors the swing result."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass24Round14(unittest.TestCase):
    def test_swing_config_ctx_guards(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("function GemkinMine.swing(p, id, ctx)"):s.index("-- a rare roll bent by her Luck")]
        self.assertIn('local ctxTable = if type(ctx) == "table" then ctx else {}', block)
        self.assertIn('local refs = if type(G.tierReference) == "table" then G.tierReference else {}', block)
        self.assertIn('local ref = refs[s.tier] or refs[1] or 20', block)
        self.assertIn('local bonus = GemkinMine.bonus(id, ctxTable)', block)
        self.assertIn('enduranceFactor(s, ref, ctxTable.worked or 0)', block)
        self.assertIn('local luckK = if type(G.luckK) == "table" then G.luckK else {}', block)
        self.assertNotIn('local ref = G.tierReference[s.tier] or G.tierReference[1]', block)
