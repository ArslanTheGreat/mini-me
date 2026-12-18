"""Map pass 22 round 9: GemGrowth.refill trusts a non-table p.team and non-table worker entries."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass22Round9(unittest.TestCase):
    def test_refill_team_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('function Growth.refill(p)\n\tif type(p) ~= "table" then return math.max(C.refillFloor, 1) end', s)
        self.assertIn('for _,worker in ipairs(if type(p.team) == "table" then p.team else {}) do', s)
        self.assertIn('if type(worker) ~= "table" then continue end', s)
