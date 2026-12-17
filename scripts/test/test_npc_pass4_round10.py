"""NPC pass 4 round 10: doorways stay clear of people and trails"""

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


class NpcPass4Round10(unittest.TestCase):
    def test_clear_of_doors(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function clearOfDoors", code, path)
            helper = code[code.index("local function clearOfDoors"):code.index("local MIN_SPOT")]
            self.assertIn("d.Position.X - x", helper, path)
            self.assertIn("20.25", helper, path)
            self.assertIn("clearOfDoors(cx, cz)", code, path)
            self.assertIn("clearOfDoors(sx, sz)", code, path)


if __name__ == "__main__":
    unittest.main()
