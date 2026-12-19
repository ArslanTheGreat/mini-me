"""NPC pass 10 round 08: TownFolk.pathClear refuses malformed waypoint entries."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round08(unittest.TestCase):

    def test_path_clear_point_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function pathClear"):code.index("local started = false")]
            self.assertIn("if not pathPointOk(a) or not pathPointOk(b) then", block, path)
            self.assertIn("return false", block, path)
            self.assertLess(block.index("if not pathPointOk(a) or not pathPointOk(b) then"), block.index("local dx, dz = b.X - a.X, b.Z - a.Z"))


if __name__ == "__main__":
    unittest.main()
