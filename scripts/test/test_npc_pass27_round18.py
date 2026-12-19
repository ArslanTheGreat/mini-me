"""NPC pass 27 round 18: DeepWell.start guards creating, naming and attaching the remotes folder inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start()'):code.index('return DeepWell')]
                flat = " ".join(block.split())
                self.assertIn('local okMakeRemotes = pcall(function() remotes = Instance.new("Folder") remotes.Name = "DeepWellRemotes" remotes.Parent = ReplicatedStorage end)', flat, path)
                self.assertIn('if not okMakeRemotes then remotes = nil end', flat, path)
                self.assertIn('remotes = Instance.new("Folder")', block, path)
                self.assertIn('remotes.Name = "DeepWellRemotes"', block, path)
                self.assertIn('remotes.Parent = ReplicatedStorage', block, path)


if __name__ == "__main__":
    unittest.main()
