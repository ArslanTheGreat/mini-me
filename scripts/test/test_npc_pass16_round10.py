"""NPC pass 16 round 10: NpcTalk Triggered guards the remote IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round10(unittest.TestCase):

    def test_triggered_remote_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("prompt.Triggered:Connect(function(player)"):code.index("local displayName = nameFor(model)")]
            self.assertIn("local okRemote, isRemote = pcall(function()", block, path)
            self.assertIn('return remote:IsA("RemoteEvent")', block, path)
            self.assertIn("if not okRemote or not isRemote then", block, path)


if __name__ == "__main__":
    unittest.main()
