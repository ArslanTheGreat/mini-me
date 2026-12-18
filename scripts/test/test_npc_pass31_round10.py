"""NPC pass 31 round 10: TownFolk floorAt guards raycast params create and field writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function floorAt'):code.index('local function clearAt')]
                flat = " ".join(block.split())
                self.assertIn('local okParams, params = pcall(function()', flat, path)
                self.assertIn('local params = RaycastParams.new()', flat, path)
                self.assertIn('if not okParams or not params then', flat, path)
                self.assertIn('pcall(function() params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {} params.RespectCanCollide = true params.IgnoreWater = true end)', flat, path)
                self.assertIn('params.RespectCanCollide = true', block, path)

if __name__ == "__main__":
    unittest.main()
