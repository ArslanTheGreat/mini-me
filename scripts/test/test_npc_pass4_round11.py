"""NPC pass 4 round 11: Deep Well girl faces vary"""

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


class NpcPass4Round11(unittest.TestCase):
    def test_girl_faces(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            traits = src[src.index("local GIRL_TRAITS = {"):src.index("local function buildGirl")]
            faces = re.findall(r'(\w+) = \{[^{}]*face = "(\w+)"', traits)
            self.assertEqual({"miner": "bright", "fighter": "narrow"}, dict(faces), path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn("face = trait.face or \"round\"", build, path)


if __name__ == "__main__":
    unittest.main()
