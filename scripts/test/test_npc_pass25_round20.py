"""NPC pass 25 round 20: DeepWell.start guards the DeepWellRemotes lookup and old remotes destroy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okFindRemotes, remotes = pcall(function() local remotes = ReplicatedStorage:FindFirstChild("DeepWellRemotes") return remotes end)', flat, path)
                self.assertIn('if not okFindRemotes then remotes = nil end', flat, path)
                self.assertIn('if remotes then pcall(function() remotes:Destroy() end) end', flat, path)
                self.assertIn('local remotes = ReplicatedStorage:FindFirstChild("DeepWellRemotes")', block, path)
                self.assertIn('remotes.Name = "DeepWellRemotes"', block, path)


if __name__ == "__main__":
    unittest.main()
