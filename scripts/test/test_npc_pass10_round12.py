"""NPC pass 10 round 12: TalkBox follows a replaced HG_Talk remote."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round12(unittest.TestCase):

    def test_talkbox_rebinds_remote(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function bindRemote(event)", code, path)
            self.assertIn("if not event or event == boundRemote then", code, path)
            self.assertIn("boundRemote = event", code, path)
            self.assertIn("event.OnClientEvent:Connect(TalkBox.say)", code, path)
            self.assertIn('remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)', code, path)
            self.assertIn("bindRemote(remote)", code, path)
            watch = code[code.index("local function watch()"):code.index("remote = ReplicatedStorage:WaitForChild")]
            self.assertIn('local live = ReplicatedStorage:FindFirstChild("HG_Talk")', watch, path)
            # Pass 16 source commit aba5500e: the live remote IsA is guarded inside pcall.
            self.assertIn("local okLive, isLive = pcall(function()", watch, path)
            self.assertIn("if live and live ~= boundRemote and okLive and isLive then", watch, path)


if __name__ == "__main__":
    unittest.main()
