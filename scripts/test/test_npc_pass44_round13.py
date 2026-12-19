"""NPC pass 44 round 13: TownFolk.findSpot guards the ring offset position math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function findSpot'):code.index('local MAX_PATH_SAMPLES = 512')]
                flat = " ".join(block.split())
                self.assertIn('local okSpotPos, cx, cz = pcall(function() local cx, cz = x + off[1], z + off[2] return cx, cz end) if not okSpotPos then cx, cz = x, z end', flat, path)
                self.assertIn('local cx, cz = x + off[1], z + off[2]', block, path)
                self.assertIn('local okSpotPos, cx, cz = pcall(function()', block, path)
                self.assertIn('if not okSpotPos then', block, path)


if __name__ == "__main__":
    unittest.main()
