"""NPC pass 40 round 19: DeepWell.beginPaidPull guards the busy lock set inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function beginPaidPull'):code.index('local function endPaidPull')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() busy[player] = true end)', flat, path)
                self.assertIn('busy[player] = true', block, path)
                self.assertIn('if now < readyAt then', block, path)


if __name__ == "__main__":
    unittest.main()
