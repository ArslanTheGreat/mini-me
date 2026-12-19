"""Map pass 22 round 8: GemGrowth.bag indexes core entries that are not tables, erroring the bag view."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass22Round8(unittest.TestCase):
    def test_bag_core_table_guard(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('for _,core in ipairs(if type(p.cores) == "table" then p.cores else {}) do', s)
        self.assertIn('if type(core) ~= "table" then continue end', s)
