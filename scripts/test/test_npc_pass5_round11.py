"""NPC pass 5 round 11: door clearance scales with door size"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass5Round11(unittest.TestCase):

    def test_door_clearance_size(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            helper = code[code.index("local function clearOfDoors"):code.index("local MIN_SPOT")]
            self.assertIn("local span = math.max(d.Size.X, d.Size.Z)", helper, path)
            self.assertIn("local clear = math.max(4.5, span * 0.5 + 1.5)", helper, path)
            self.assertIn("math.max(20.25, clear * clear)", helper, path)
            self.assertIn("d.Position.X - x", helper, path)
            self.assertIn("clearOfDoors(cx, cz)", code, path)
            self.assertIn("clearOfDoors(sx, sz)", code, path)


if __name__ == "__main__":
    unittest.main()
