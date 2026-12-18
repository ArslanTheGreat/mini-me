"""NPC pass 10 round 06: TownFolk.nearestDoorway skips destroyed and non-finite doors."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round06(unittest.TestCase):

    def test_nearest_doorway_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearestDoorway"):code.index("local function clearOfDoors")]
            # Pass 16 source commit aba5500e: door Parent is read inside pcall before the position check.
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("if okParent and alive then", block, path)
            self.assertIn("local okPos, here = pcall(function()", block, path)
            self.assertIn("return d.Position", block, path)
            self.assertIn("finite(here.X) and finite(here.Y) and finite(here.Z)", block, path)
            self.assertIn('if type(px) == "number" and type(pz) == "number" and finite(px) and finite(pz) then', block, path)
            self.assertNotIn("local dist = (d.Position - pos).Magnitude", block, path)


if __name__ == "__main__":
    unittest.main()
