"""NPC pass 26 round 11: People.walkLoop guards the Humanoid lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('local okFindHumanoid, humanoid = pcall(function() local humanoid = model:FindFirstChildOfClass("Humanoid") return humanoid end)', flat, path)
                self.assertIn('if not okFindHumanoid then humanoid = nil end', flat, path)
                self.assertIn('local humanoid = model:FindFirstChildOfClass("Humanoid")', block, path)
                self.assertIn('if not humanoid or not root or not okRoot or not isRoot then', block, path)


if __name__ == "__main__":
    unittest.main()
