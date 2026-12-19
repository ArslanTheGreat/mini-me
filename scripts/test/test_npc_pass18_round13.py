"""NPC pass 18 round 13: Guidance.coreSpot guards the core IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round13(unittest.TestCase):

    def test_core_spot_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function coreSpot"):code.index("local function benchSpot")]
            self.assertIn("local okCore, isCore = pcall(function()", block, path)
            self.assertIn('return core:IsA("BasePart")', block, path)
            self.assertIn("if core and okCore and isCore then", block, path)
            self.assertNotIn('if core and core:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
