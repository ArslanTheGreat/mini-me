"""NPC pass 40 round 19: DeepWell.pulse guards the portal beam fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse()'):code.index('local function bump')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() beam = nil end)', flat, path)
                self.assertIn('beam = nil', block, path)
                self.assertIn('if not okBeam then', block, path)


if __name__ == "__main__":
    unittest.main()
