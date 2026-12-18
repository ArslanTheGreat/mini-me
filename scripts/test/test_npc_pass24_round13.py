"""NPC pass 24 round 13: TownFolk.floorAt guards the hit Position Y read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function floorAt'):code.index('local function clearAt')]
                flat = " ".join(block.split())
                self.assertIn('local okY, y = pcall(function() local y = pos.Y return y end)', flat, path)
                self.assertIn('if not okY then y = nil end', flat, path)
                self.assertIn('local y = pos.Y', block, path)
                self.assertIn('if type(y) ~= "number" or y ~= y or math.abs(y) == math.huge then', block, path)


if __name__ == "__main__":
    unittest.main()
