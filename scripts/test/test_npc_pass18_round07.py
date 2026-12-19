"""NPC pass 18 round 07: People.walkLoop guards the descendant BasePart IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round07(unittest.TestCase):

    def test_walkloop_descendant_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            loop = block[block.index("root.Anchored = false"):block.index("humanoid.WalkSpeed = walkSpeed")]
            self.assertIn("local okPart, isPart = pcall(function()", loop, path)
            self.assertIn('return d:IsA("BasePart")', loop, path)
            self.assertIn("if okPart and isPart then", loop, path)
            self.assertNotIn('if d:IsA("BasePart") then', loop, path)


if __name__ == "__main__":
    unittest.main()
