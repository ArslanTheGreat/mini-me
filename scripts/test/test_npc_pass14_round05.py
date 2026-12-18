"""NPC pass 14 round 05: People.place reads root.Position inside pcall for the floor offset"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round05(unittest.TestCase):

    def test_place_root_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local okRoot, rootPos = pcall(function()", block, path)
            self.assertIn("return root.Position", block, path)
            self.assertIn("local rootY = if okRoot and rootPos then rootPos.Y else nil", block, path)
            self.assertNotIn("local rootY = root.Position.Y", block, path)


if __name__ == "__main__":
    unittest.main()
