"""NPC pass 24 round 06: NpcTalk trigger guards the HG_TalkHold write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('dressed += 1')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() acquireHold(player, model) end)', flat, path)
                self.assertIn('acquireHold(player, model)', block, path)


if __name__ == "__main__":
    unittest.main()
