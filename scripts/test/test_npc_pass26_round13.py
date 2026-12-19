"""NPC pass 26 round 13: TownFolk.start guards creating, naming and attaching the TownFolk folder inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('local okMakeHolder = pcall(function() holder = Instance.new("Folder") holder.Name = "TownFolk" holder.Parent = workspace end)', flat, path)
                self.assertIn('if not okMakeHolder then holder = nil end', flat, path)
                self.assertIn('holder = Instance.new("Folder")', block, path)
                self.assertIn('holder.Name = "TownFolk"', block, path)
                self.assertIn('holder.Parent = workspace', block, path)


if __name__ == "__main__":
    unittest.main()
