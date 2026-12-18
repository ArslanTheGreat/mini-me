"""NPC pass 31 round 20: DeepWell control Pull guards DeepWell.pull call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if action == "Pull" then'):code.index('if action == "Seed" then')]
                flat = " ".join(block.split())
                self.assertIn('local okPull, result = pcall(DeepWell.pull, who)', flat, path)
                self.assertIn('if not okPull or type(result) ~= "table" then', flat, path)
                self.assertIn('result = { ok = false, reason = "pull failed" }', flat, path)

if __name__ == "__main__":
    unittest.main()
