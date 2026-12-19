"""NPC pass 40 round 18: DeepWell.pulse guards the portal face fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse()'):code.index('local function bump')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() face = nil end)', flat, path)
                self.assertIn('face = nil', block, path)
                self.assertIn('if not okFace then', block, path)


if __name__ == "__main__":
    unittest.main()
