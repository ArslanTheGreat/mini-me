"""NPC pass 44 round 14: TownFolk.pathSamples guards the path sample fraction math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathSamples'):code.index('local function pathClear')]
                flat = " ".join(block.split())
                self.assertIn('local okT, t = pcall(function() local t = s / samples return t end) if not okT or type(t) ~= "number" then t = 0 end', flat, path)
                self.assertIn('local t = s / samples', block, path)
                self.assertIn('local okT, t = pcall(function()', block, path)
                self.assertIn('if not okT or type(t) ~= "number" then', block, path)


if __name__ == "__main__":
    unittest.main()
