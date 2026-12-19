"""NPC pass 44 round 10: People.animateIdle guards the local look vector fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateIdle'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() localPoint = nil end)', flat, path)
                self.assertIn('localPoint = nil', block, path)
                self.assertIn('if not okLocal then', block, path)


if __name__ == "__main__":
    unittest.main()
