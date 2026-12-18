"""NPC pass 34 round 14: People.walkLoop guards root lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('local okFindRoot, root = pcall(function() local root = model:FindFirstChild("HumanoidRootPart") return root end)', flat, path)
                self.assertIn('if not okFindRoot then root = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
