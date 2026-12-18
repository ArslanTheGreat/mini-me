"""NPC pass 32 round 06: DeepWell.pullMany guards rollOnce loop call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pullMany'):code.index('local function part')]
                flat = " ".join(block.split())
                self.assertIn('local okRoll, rolled = pcall(rollOnce, player)', flat, path)
                self.assertIn('if okRoll and type(rolled) == "table" then table.insert(results, rolled) end', flat, path)

if __name__ == "__main__":
    unittest.main()
