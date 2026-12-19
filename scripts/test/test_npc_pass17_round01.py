"""NPC pass 17 round 01: People.build guards the descendant BasePart IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round01(unittest.TestCase):

    def test_build_descendant_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            loop = build[build.index("for _, d in ipairs(model:GetDescendants()) do"):build.index("if humanoid then")]
            self.assertIn("local okPart, isPart = pcall(function()", loop, path)
            self.assertIn('return d:IsA("BasePart")', loop, path)
            self.assertIn("if okPart and isPart then", loop, path)


if __name__ == "__main__":
    unittest.main()
