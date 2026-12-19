"""Map pass 25 round 5: GemGrowth.cut calls node:GetAttribute and indexes grade names without checking node or q, so a bad node or grade errors the gem cut."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass25Round5(unittest.TestCase):
    def test_cut_node_and_grade_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.cut(p,node,q)"):s.index("function Growth.bag(p)")]
        self.assertIn('if typeof(node) ~= "Instance" then return end', block)
        self.assertIn('if type(q) ~= "number" or q ~= q or q == math.huge or q == -math.huge then return end', block)
        self.assertIn('q = math.clamp(math.floor(q), 1, type(Config.gradeNames) == "table" and #Config.gradeNames or 1)', block)
        self.assertLess(block.index('typeof(node) ~= "Instance"'), block.index('node:GetAttribute("Variant")'))
