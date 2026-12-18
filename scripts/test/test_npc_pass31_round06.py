"""NPC pass 31 round 06: People build guards desc scale writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local accent = cfg.accent'):code.index('if clothingId(cfg.shirtId) then')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() desc.HeightScale = safeScale(cfg.height) desc.WidthScale = safeScale(cfg.width) desc.DepthScale = safeScale(cfg.width) desc.HeadScale = 1 desc.BodyTypeScale = 0 desc.ProportionScale = 0 desc.GraphicTShirt = 0 end)', flat, path)
                self.assertIn('desc.HeadScale = 1', block, path)

if __name__ == "__main__":
    unittest.main()
