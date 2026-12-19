"""NPC pass 38 round 19: DeepWell.pulse guards the ring stone Name check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('local okRing, isRing = pcall(function() if child.Name == "Ring stone" and okChild and isPart then return true end return false end)', flat, path)
                self.assertIn('if okRing and isRing then table.insert(rings, child) end', flat, path)
                self.assertIn('if child.Name == "Ring stone" and okChild and isPart then', block, path)
                self.assertIn('table.insert(rings, child)', block, path)


if __name__ == "__main__":
    unittest.main()
