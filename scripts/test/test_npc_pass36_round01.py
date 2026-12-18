"""NPC pass 36 round 01: DeepWell.start guards remote setup warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start'):code.rindex('return DeepWell')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[DeepWell] remote setup failed; skipping start") end)', flat, path)


if __name__ == "__main__":
    unittest.main()
