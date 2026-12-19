"""NPC pass 13 round 01: People waypointOk reads waypoint fields inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round01(unittest.TestCase):

    def test_waypointOk_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function waypointOk"):code.index("function People.walkLoop")]
            self.assertIn("local ok, x, y, z = pcall(function()", block, path)
            self.assertIn("return wp.X, wp.Y, wp.Z", block, path)
            self.assertIn('return ok and type(x) == "number" and type(y) == "number" and type(z) == "number"', block, path)
            self.assertNotIn("local x, y, z = wp.X, wp.Y, wp.Z", block, path)


if __name__ == "__main__":
    unittest.main()
