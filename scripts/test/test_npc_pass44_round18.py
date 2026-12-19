"""NPC pass 44 round 18: DeepWell.rollRank guards the running weight addition inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function rollRank'):code.index('local function rankAtLeast')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() run += weight end)', flat, path)
                self.assertIn('run += weight', block, path)
                self.assertIn('if roll <= run then', block, path)


if __name__ == "__main__":
    unittest.main()
