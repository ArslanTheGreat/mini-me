"""NPC pass 18 round 15: NpcTalk.start guards the existing remote IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round15(unittest.TestCase):

    def test_start_remote_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start"):code.index("activeRemote = remote")]
            self.assertIn("local okRemote, isRemote = pcall(function()", block, path)
            self.assertIn('return remote:IsA("RemoteEvent")', block, path)
            self.assertIn("if remote and (not okRemote or not isRemote) then", block, path)
            self.assertNotIn('if remote and not remote:IsA("RemoteEvent") then', block, path)


if __name__ == "__main__":
    unittest.main()
