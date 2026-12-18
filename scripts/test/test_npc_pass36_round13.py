"""NPC pass 36 round 13: People.build guards skin colour check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okSkinCheck = pcall(function() if not validColour(skin) then skin = AREA_SKIN[areaName] or Color3.fromRGB(232, 196, 168) end end)', flat, path)
                self.assertIn('if not okSkinCheck then skin = AREA_SKIN[areaName] or Color3.fromRGB(232, 196, 168) end', flat, path)


if __name__ == "__main__":
    unittest.main()
