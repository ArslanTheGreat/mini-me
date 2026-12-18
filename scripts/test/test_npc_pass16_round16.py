"""NPC pass 16 round 16: Guidance.seamSpot guards the node IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round16(unittest.TestCase):

    def test_seam_spot_node_pcall(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function seamSpot"):code.index("local function starterSpot")]
            self.assertIn("local okM, isModel = pcall(function()", block, path)
            self.assertIn('return m:IsA("Model")', block, path)
            self.assertIn("if okM and isModel and m:GetAttribute(\"Cavern\")", block, path)


if __name__ == "__main__":
    unittest.main()
