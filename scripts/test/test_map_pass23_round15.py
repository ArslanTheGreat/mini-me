"""Map pass 23 round 15: OreRevamp assign reads p.idle and idle.copies raw, so a bad profile errors team assignment."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass23Round15(unittest.TestCase):
    def test_assign_idle_tables_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('local p = session.profile\n\tif type(p) ~= "table" then return false end\n\tlocal idle = p.idle\n\tif type(idle) ~= "table" or type(idle.copies) ~= "table" then return false end', s)
