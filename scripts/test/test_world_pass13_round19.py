"""World pass 13 round 19: TravelDoors.Doors.start requires a table door list.

Fresh fault: after finding a place layout, Doors.start looped layout.doors with ipairs, so a
layout with no table door list errored before the doors could be built.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_start_guards_layout_doors_table(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Doors.start()"):s.index("for index, door in ipairs(layout.doors) do")]
            guard = 'if type(layout.doors) ~= "table" then'
            self.assertIn(guard, block, str(p))
            self.assertIn("return nil", block[block.index(guard):] if guard in block else "", str(p))
            self.assertLess(block.index("if not layout then"), block.index(guard), str(p))
            self.assertIn("holder:SetAttribute(\"TravelMessage\", Cfg.message)", block, str(p))
            self.assertLess(block.index(guard), block.index('holder:SetAttribute("TravelMessage", Cfg.message)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
