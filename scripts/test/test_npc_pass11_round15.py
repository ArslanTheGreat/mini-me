"""NPC pass 11 round 15: Guidance.seamSpot validates the player root position."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round15(unittest.TestCase):

    def test_seam_spot_root_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function seamSpot"):code.index("local function starterSpot")]
            self.assertIn("local from = SPAWN", block, path)
            self.assertIn('if root and root:IsA("BasePart") then', block, path)
            self.assertIn("from = pos", block, path)
            self.assertNotIn("local from = root and (root :: BasePart).Position or SPAWN", block, path)


if __name__ == "__main__":
    unittest.main()
