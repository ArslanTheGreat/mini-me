"""NPC pass 26 round 19: DeepWell.spawnGirls guards creating, naming and attaching the girls folder inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okMakeFolder, folder = pcall(function() local folder = Instance.new("Folder") folder.Name = "DeepWellGirls" folder.Parent = workspace return folder end)', flat, path)
                self.assertIn('if not okMakeFolder then folder = nil end', flat, path)
                self.assertIn('folder.Name = "DeepWellGirls"', block, path)
                self.assertIn('folder.Parent = workspace', block, path)


if __name__ == "__main__":
    unittest.main()
