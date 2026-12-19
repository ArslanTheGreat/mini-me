"""NPC pass 40 round 07: NpcTalk.start guards the remote wired fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start()'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() remoteWired = false end)', flat, path)
                self.assertIn('remoteWired = false', block, path)
                self.assertIn('remoteConnection = connection', block, path)


if __name__ == "__main__":
    unittest.main()
