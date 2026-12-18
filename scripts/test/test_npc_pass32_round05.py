"""NPC pass 32 round 05: DeepWell.pullMany guards saveProfile call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pullMany'):code.index('local function part')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() saveProfile(player) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
