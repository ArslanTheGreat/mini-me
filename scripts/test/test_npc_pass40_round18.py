"""NPC pass 40 round 18: DeepWell.rollOnce guards the owned count store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function rollOnce'):code.index('local function beginPaidPull')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.collection[girl.id] = owned + 1 end)', flat, path)
                self.assertIn('p.collection[girl.id] = owned + 1', block, path)
                self.assertIn('if duplicate then', block, path)


if __name__ == "__main__":
    unittest.main()
