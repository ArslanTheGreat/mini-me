"""NPC pass 13 round 07: TalkBox.bindRemote stores the live remote only after a valid IsA check"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round07(unittest.TestCase):

    def test_box_bind_validated(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function bindRemote"):code.index("local function watch")]
            self.assertIn("local okRemote, isRemote = pcall(function()", block, path)
            self.assertIn("if okRemote and isRemote then", block, path)
            self.assertLess(block.index("local okRemote, isRemote = pcall(function()"), block.index("remote = event"), path)
            self.assertLess(block.index("if okRemote and isRemote then"), block.index("remote = event"), path)
            self.assertIn("boundRemote = event", block, path)


if __name__ == "__main__":
    unittest.main()
