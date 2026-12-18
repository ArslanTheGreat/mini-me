"""NPC pass 24 round 05: NpcTalk switch-to-new-NPC cleanup guards old line and old hold clears inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('dressed += 1')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() oldSaid.Value = "" end)', flat, path)
                self.assertIn('pcall(function() previous.who:SetAttribute("HG_TalkHold", nil) end)', flat, path)
                self.assertIn('oldSaid.Value = ""', block, path)
                self.assertIn('previous.who:SetAttribute("HG_TalkHold", nil)', block, path)


if __name__ == "__main__":
    unittest.main()
