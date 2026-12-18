"""Map pass 23 round 4: GemGrowth.upgrade uses raw C.maxLevel and C.levelCost[level+1], so a short config errors or spends nil."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass23Round4(unittest.TestCase):
    def test_upgrade_config_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5', s)
        self.assertIn('local cost = if type(rawCost) == "number" and rawCost == rawCost and rawCost ~= math.huge and rawCost ~= -math.huge and rawCost >= 0 then math.floor(rawCost) else nil', s)
        self.assertIn('if not cost then return false, name.." cannot be upgraded" end', s)
