"""Map pass 22 round 7: GemGrowth.cut trusts p.inventory and team worker entries, so a corrupt profile errors a cut."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass22Round7(unittest.TestCase):
    def test_cut_profile_and_worker_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('function Growth.cut(p,node,q)\n\tif type(p) ~= "table" then return end', s)
        self.assertIn('if type(p.inventory) ~= "table" then p.inventory = {} end', s)
        self.assertIn('if type(worker) ~= "table" or type(worker.id) ~= "string" then continue end', s)
