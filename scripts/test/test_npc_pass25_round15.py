"""NPC pass 25 round 15: TownFolk.start guards the TownFolk folder lookup on restart inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okHolder, holder = pcall(function() local holder = workspace:FindFirstChild("TownFolk") return holder end)', flat, path)
                self.assertIn('if not okHolder then holder = nil end', flat, path)
                self.assertIn('local holder = workspace:FindFirstChild("TownFolk")', block, path)
                self.assertIn('holder:Destroy()', block, path)
                self.assertIn('holder = Instance.new("Folder")', block, path)


if __name__ == "__main__":
    unittest.main()
