"""NPC pass 18 round 16: NpcTalk.start PlayerRemoving guards the said IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round16(unittest.TestCase):

    def test_player_removing_said_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("Players.PlayerRemoving:Connect(function(player)"):code.index("wiredRemote = remote")]
            self.assertIn("local okSaid, isSaid = pcall(function()", block, path)
            self.assertIn('return said:IsA("StringValue")', block, path)
            self.assertIn("if said and okSaid and isSaid then", block, path)
            self.assertNotIn('if said and said:IsA("StringValue") then', block, path)


if __name__ == "__main__":
    unittest.main()
