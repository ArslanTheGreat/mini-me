"""NPC pass 34 round 03: DeepWell spawnGirls guards girls table write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function spawnGirls'):code.index('function DeepWell.pulse')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() DeepWell.girls[girl.id] = model end)', flat, path)

if __name__ == "__main__":
    unittest.main()
