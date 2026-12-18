"""NPC pass 16 round 13: TalkBox.watch guards the live remote IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round13(unittest.TestCase):

    def test_watch_live_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function watch"):code.index("remote = ReplicatedStorage:WaitForChild")]
            self.assertIn("local okLive, isLive = pcall(function()", block, path)
            self.assertIn('return live:IsA("RemoteEvent")', block, path)
            self.assertIn("if live and live ~= boundRemote and okLive and isLive then", block, path)


if __name__ == "__main__":
    unittest.main()
