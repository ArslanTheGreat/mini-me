"""NPC pass 12 round 01: People.stand stores root only when it is a BasePart."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round01(unittest.TestCase):

    def test_stand_root_basepart(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.stand"):code.index("function People.sit")]
            # Pass 18 source commit a8b8ad584: stand guards the root IsA check inside pcall.
            self.assertIn("local okRoot, isRoot = pcall(function()", block, path)
            self.assertIn('return root:IsA("BasePart")', block, path)
            self.assertIn("if root and (not okRoot or not isRoot) then", block, path)
            self.assertIn("root = nil", block, path)
            self.assertIn("root = root,", block, path)


if __name__ == "__main__":
    unittest.main()
