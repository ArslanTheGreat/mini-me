"""NPC pass 15 round 11: TownFolk.cacheDoors guards descendant IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round11(unittest.TestCase):

    def test_cachedoors_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function cacheDoors"):code.index("local function nearestDoorway")]
            self.assertIn("local okPart, isPart = pcall(function()", block, path)
            self.assertIn('return d:IsA("BasePart")', block, path)
            self.assertIn("if okPart and isPart then", block, path)


if __name__ == "__main__":
    unittest.main()
