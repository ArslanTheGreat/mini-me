"""NPC pass 25 round 11: People.place guards the root HumanoidRootPart lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place'):code.index('local function untrack')]
                flat = " ".join(block.split())
                self.assertIn('local okFindRoot, root = pcall(function() local root = model:FindFirstChild("HumanoidRootPart") return root end)', flat, path)
                self.assertIn('if not okFindRoot then root = nil end', flat, path)
                self.assertIn('local root = model:FindFirstChild("HumanoidRootPart")', block, path)
                self.assertIn('local okRoot, isRoot = pcall(function()', block, path)
                self.assertIn('if not root or not okRoot or not isRoot then', block, path)


if __name__ == "__main__":
    unittest.main()
