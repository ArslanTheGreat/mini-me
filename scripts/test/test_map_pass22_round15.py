"""Map pass 22 round 15: OreRevamp.hit compares raw p.pick to pickNeed, throwing when p.pick is a string or table."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass22Round15(unittest.TestCase):
    def test_hit_pick_number_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('local rawPick = if type(p) == "table" then p.pick else nil', s)
        self.assertIn('if ownedPick < pickNeed then', s)
        self.assertNotIn('if (p.pick or 1) < pickNeed then', s)
