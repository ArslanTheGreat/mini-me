"""NPC pass 5 round 04: Deep Well girl area tag"""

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


class NpcPass5Round04(unittest.TestCase):

    def test_girls_area(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn('role = "girl",', build, path)
            self.assertIn('area = "deepwell",', build, path)
            order = build.index('role = "girl",')
            self.assertLess(order, build.index('area = "deepwell",'), path)


if __name__ == "__main__":
    unittest.main()
