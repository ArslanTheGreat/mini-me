"""NPC pass 13 round 11: Guidance.seamSpot reads a model pivot inside pcall and checks it is finite"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round11(unittest.TestCase):

    def test_seam_spot_pivot(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function seamSpot"):code.index("local function starterSpot")]
            self.assertIn("local okPivot, pos = pcall(function()", block, path)
            self.assertIn("return m:GetPivot().Position", block, path)
            self.assertIn("if okPivot and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then", block, path)
            self.assertNotIn("local pos = m:GetPivot().Position", block, path)


if __name__ == "__main__":
    unittest.main()
