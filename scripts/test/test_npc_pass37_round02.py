"""NPC pass 37 round 02: DeepWell.paidPull guards pull failed warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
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


if __name__ == "__main__":
    unittest.main()
