"""NPC pass 38 round 03: DeepWell.paidPull guards endPaidPull call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function paidPull'):code.index('function DeepWell.pull')]
                flat = " ".join(block.split())
                self.assertIn('pcall(endPaidPull, player, ok and type(result) == "table" and result.ok == true)', flat, path)


if __name__ == "__main__":
    unittest.main()
