"""NPC pass 44 round 15: TownFolk.pathSamples guards the path segment delta and length math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathSamples'):code.index('local function pathClear')]
                flat = " ".join(block.split())
                self.assertIn('local okSeg, dx, dz, length = pcall(function() local dx, dz = b.X - a.X, b.Z - a.Z local length = math.sqrt(dx * dx + dz * dz) return dx, dz, length end) if not okSeg then dx, dz, length = 0, 0, 0 end', flat, path)
                self.assertIn('local dx, dz = b.X - a.X, b.Z - a.Z', block, path)
                self.assertIn('local length = math.sqrt(dx * dx + dz * dz)', block, path)
                self.assertIn('if not okSeg then', block, path)


if __name__ == "__main__":
    unittest.main()
