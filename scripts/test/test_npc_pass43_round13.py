"""NPC pass 40 round 13: TownFolk.floorAt guards the raycast fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round13(unittest.TestCase):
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
                self.assertIn('pcall(function() hit = nil end)', flat, path)
                self.assertIn('hit = nil', block, path)
                self.assertIn('if not okRay then', block, path)


if __name__ == "__main__":
    unittest.main()
