"""NPC pass 9 round 11: TownFolk.clearOfDoors skips destroyed and non-finite doors."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round11(unittest.TestCase):

    def test_clear_of_doors_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            doors = code[code.index("local function clearOfDoors"):code.index("local MIN_SPOT")]
            # Pass 16 source commit aba5500e: door Parent is read inside pcall before the position check.
            self.assertIn("local okParent, alive = pcall(function()", doors, path)
            self.assertIn("if okParent and alive then", doors, path)
            self.assertIn("local ok, pos, size = pcall(function()", doors, path)
            self.assertIn("return d.Position, d.Size", doors, path)
            self.assertIn("local okFields, px, pz, sx, sz = pcall(function()", doors, path)
            self.assertIn('type(dx) == "number" and type(dz) == "number"', doors, path)
            self.assertIn("dx == dx and dz == dz", doors, path)
            self.assertIn("math.abs(dx) ~= math.huge and math.abs(dz) ~= math.huge", doors, path)
            self.assertIn("type(span) == \"number\" and span == span and math.abs(span) ~= math.huge", doors, path)
            self.assertLess(doors.index("if okParent and alive then"),
                            doors.index("local dx, dz = px - x, pz - z"), path)


if __name__ == "__main__":
    unittest.main()
