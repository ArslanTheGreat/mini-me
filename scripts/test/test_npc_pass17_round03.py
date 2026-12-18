"""NPC pass 17 round 03: People.place guards the root IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round03(unittest.TestCase):

    def test_place_root_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            place = code[code.index("local function place"):code.index("local function untrack")]
            block = place[place.index('local root = model:FindFirstChild("HumanoidRootPart")'):place.index("local foot =")]
            self.assertIn("local okRoot, isRoot = pcall(function()", block, path)
            self.assertIn('return root:IsA("BasePart")', block, path)
            self.assertIn("if not root or not okRoot or not isRoot then", block, path)


if __name__ == "__main__":
    unittest.main()
