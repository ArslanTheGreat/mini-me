"""NPC pass 6 round 09: door cache matches any door case"""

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


class NpcPass6Round09(unittest.TestCase):

    def test_door_case(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            cache = code[code.index("local function cacheDoors"):code.index("local function nearestDoorway")]
            # Pass 17 source commit f185fd21: a non-string door Name is rejected before lowering.
            self.assertIn("local rawName = d.Name", cache, path)
            self.assertIn('if type(rawName) == "string" then', cache, path)
            self.assertIn("local label = string.lower(rawName)", cache, path)
            self.assertIn('string.find(label, "door", 1, true)', cache, path)


if __name__ == "__main__":
    unittest.main()
