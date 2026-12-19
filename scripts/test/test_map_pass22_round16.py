"""Map pass 22 round 16: OreRevamp.grant indexes p.inventory and adds raw values without guards."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass22Round16(unittest.TestCase):
    def test_grant_inventory_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        old = 'local function grant(p,key,n)\n\tp.inventory[key] = (p.inventory[key] or 0)+n\nend'
        self.assertNotIn(old, s)
        self.assertIn('local function grant(p,key,n)\n\tif type(p) ~= "table" or type(key) ~= "string" then return end\n\tif type(p.inventory) ~= "table" then p.inventory = {} end', s)
