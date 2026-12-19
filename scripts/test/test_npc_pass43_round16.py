"""NPC pass 40 round 16: TownFolk.pathClear guards the path sample point math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathClear'):code.index('function TownFolk.start()')]
                flat = " ".join(block.split())
                self.assertIn('local okPoint, t, sx, sz = pcall(function() local t = s / samples local sx, sz = a.X + dx * t, a.Z + dz * t return t, sx, sz end) if not okPoint then t, sx, sz = 0, a.X, a.Z end', flat, path)
                self.assertIn('local t = s / samples', block, path)
                self.assertIn('local sx, sz = a.X + dx * t, a.Z + dz * t', block, path)
                self.assertIn('if not okPoint then', block, path)


if __name__ == "__main__":
    unittest.main()
