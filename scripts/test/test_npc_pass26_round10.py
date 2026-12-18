"""NPC pass 26 round 10: People.stand guards the HumanoidRootPart lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.stand'):code.index('function People.sit')]
                flat = " ".join(block.split())
                self.assertIn('local okFindStandRoot, root = pcall(function() local root = model:FindFirstChild("HumanoidRootPart") return root end)', flat, path)
                self.assertIn('if not okFindStandRoot then root = nil end', flat, path)
                self.assertIn('local root = model:FindFirstChild("HumanoidRootPart")', block, path)
                self.assertIn('local okRoot, isRoot = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
