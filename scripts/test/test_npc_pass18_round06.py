"""NPC pass 18 round 06: People.walkLoop guards the root IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round06(unittest.TestCase):

    def test_walkloop_root_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("local okRoot, isRoot = pcall(function()", block, path)
            self.assertIn('return root:IsA("BasePart")', block, path)
            self.assertIn("if not humanoid or not root or not okRoot or not isRoot then", block, path)
            self.assertNotIn('if not humanoid or not root or not root:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
