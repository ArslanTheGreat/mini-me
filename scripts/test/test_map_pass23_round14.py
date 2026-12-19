"""Map pass 23 round 14: OreRevamp.join treats a non-table profile or non-table idle/team as valid and errors setting copies."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass23Round14(unittest.TestCase):
    def test_join_profile_tables_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('if type(p) ~= "table" or not ready(player) then return end', s)
        self.assertIn('if type(p.idle) ~= "table" then p.idle = {} end', s)
        self.assertIn('if type(p.team) ~= "table" then p.team = {} end', s)
        self.assertIn('if type(p.idle.copies) ~= "table" then p.idle.copies = {} end', s)
