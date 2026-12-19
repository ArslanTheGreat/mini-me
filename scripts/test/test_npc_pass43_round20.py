"""NPC pass 40 round 20: DeepWell.pulse guards the portal light fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse()'):code.index('local function bump')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() _light = nil end)', flat, path)
                self.assertIn('_light = nil', block, path)
                self.assertIn('if not okLight then', block, path)


if __name__ == "__main__":
    unittest.main()
