"""NPC pass 36 round 15: People.walkLoop guards path point creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('local okPoint, point = pcall(function() local point = Vector3.new(wp.X, wp.Y, wp.Z) return point end)', flat, path)
                self.assertIn('if okPoint then path[index] = point end', flat, path)


if __name__ == "__main__":
    unittest.main()
