"""NPC pass 17 round 02: People.build guards the root PrimaryPart IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round02(unittest.TestCase):

    def test_build_root_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            block = build[build.index('local root = model:FindFirstChild("HumanoidRootPart")'):build.index('for _, name in ipairs({ "Head"')]
            self.assertIn("local okPrimary, isPrimary = pcall(function()", block, path)
            self.assertIn('return root:IsA("BasePart")', block, path)
            self.assertIn("if root and okPrimary and isPrimary then", block, path)
            self.assertIn("model.PrimaryPart = root", block, path)


if __name__ == "__main__":
    unittest.main()
