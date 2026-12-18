"""Map pass 23 round 16: OreRevamp.tickTeam reads p.idle, idle.copies and p.team raw, so a bad profile errors the idle ore heartbeat."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass23Round16(unittest.TestCase):
    def test_tick_team_tables_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('local p = session.profile\n\tif type(p) ~= "table" then return end\n\tlocal idle = p.idle\n\tif type(idle) ~= "table" or type(idle.copies) ~= "table" then return end', s)
        self.assertIn('for _,g in ipairs(if type(p.team) == "table" then p.team else {}) do\n\t\tif type(g) ~= "table" then continue end', s)
