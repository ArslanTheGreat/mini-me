"""NPC pass 36 round 14: People.build guards shirt and trousers colour checks inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okShirtCheck = pcall(function() if not validColour(shirt) then shirt = AREA_SHIRT[areaName] or Color3.fromRGB(72, 104, 148) end end)', flat, path)
                self.assertIn('if not okShirtCheck then shirt = AREA_SHIRT[areaName] or Color3.fromRGB(72, 104, 148) end', flat, path)
                self.assertIn('local okTrousersCheck = pcall(function() if not validColour(trousers) then trousers = AREA_TROUSERS[areaName] or Color3.fromRGB(58, 62, 74) end end)', flat, path)
                self.assertIn('if not okTrousersCheck then trousers = AREA_TROUSERS[areaName] or Color3.fromRGB(58, 62, 74) end', flat, path)


if __name__ == "__main__":
    unittest.main()
