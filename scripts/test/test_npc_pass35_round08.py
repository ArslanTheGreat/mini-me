"""NPC pass 35 round 08: TownFolk.pathSamples guards sample point creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathSamples'):code.index('local function pathClear')]
                flat = " ".join(block.split())
                self.assertIn('local okSample, sample = pcall(function() return Vector3.new(a.X + dx * t, a.Y, a.Z + dz * t) end)', flat, path)
                self.assertIn('if okSample and sample then table.insert(out, sample) end', flat, path)

if __name__ == "__main__":
    unittest.main()
