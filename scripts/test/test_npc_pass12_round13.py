"""NPC pass 12 round 13: TalkBox.bindRemote guards the event IsA check"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round13(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function bindRemote"):code.index("local function watch")]
            self.assertIn("local okRemote, isRemote = pcall(function()", block, path)
            self.assertIn('return event:IsA("RemoteEvent")', block, path)
            self.assertIn("if okRemote and isRemote then", block, path)
            self.assertNotIn('if event:IsA("RemoteEvent") then', block, path)


if __name__ == "__main__":
    unittest.main()
