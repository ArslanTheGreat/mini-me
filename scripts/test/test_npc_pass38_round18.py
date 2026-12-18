"""NPC pass 38 round 18: DeepWell.paidPull guards the pull failed warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function paidPull'):code.index('function DeepWell.pull')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[DeepWell] pull failed: " .. tostring(result)) end)', flat, path)
                self.assertIn('warn("[DeepWell] pull failed: " .. tostring(result))', block, path)
                self.assertIn('if not ok then', block, path)


if __name__ == "__main__":
    unittest.main()
