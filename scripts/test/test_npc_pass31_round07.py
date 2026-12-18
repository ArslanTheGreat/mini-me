"""NPC pass 31 round 07: People build guards desc shirt and pants writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('pcall(function()\n\t\tif clothingId(cfg.shirtId) then'):code.index('local ok, model = pcall')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() if clothingId(cfg.shirtId) then desc.Shirt = math.floor(cfg.shirtId) end if clothingId(cfg.pantsId) then desc.Pants = math.floor(cfg.pantsId) end end)', flat, path)
                self.assertIn('desc.Shirt = math.floor(cfg.shirtId)', block, path)
                self.assertIn('desc.Pants = math.floor(cfg.pantsId)', block, path)

if __name__ == "__main__":
    unittest.main()
