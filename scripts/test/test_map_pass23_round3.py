"""Map pass 23 round 3: GemGrowth.upgrade trusts a non-table profile, inventory or gemkin table and errors the upgrade write."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass23Round3(unittest.TestCase):
    def test_upgrade_profile_tables_guard(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('function Growth.upgrade(p,id)\n\tif type(p) ~= "table" then return false, "No profile" end', s)
        self.assertIn('if type(p.inventory) ~= "table" then p.inventory = {} end', s)
        self.assertIn('if type(p.gemkin) ~= "table" then p.gemkin = {} end', s)
        self.assertNotIn('p.gemkin = p.gemkin or {}', s)
