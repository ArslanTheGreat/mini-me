"""NPC pass 18 round 17 refreshed: closed handler clears only this player's hold safely."""
from __future__ import annotations
import unittest
from scripts.test import npc_v794_helpers as H
class NpcPass18Round17(unittest.TestCase):
    def test_closed_handler_said_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("return remote.OnServerEvent:Connect(function(player, action)"):code.index("local dressed, prompts, totalPrompts = 0, 0, 0")]
            self.assertIn("closedBusy = releaseHold(player, previous.who)", block, path)
            self.assertIn("if not closedBusy then", block, path)
            self.assertIn("pcall(function()", block, path)
            self.assertIn('said:IsA("StringValue")', block, path)
if __name__ == "__main__":
    unittest.main()
