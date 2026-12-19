"""NPC pass 40 round 13: TownFolk.pathSamples guards the sample count floor inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathSamples'):code.index('local function pathClear')]
                flat = " ".join(block.split())
                self.assertIn('local okSamples, sampleCount = pcall(function() samples = math.max(1, samples) return samples end)', flat, path)
                self.assertIn('if okSamples and type(sampleCount) == "number" then samples = sampleCount else samples = 1 end', flat, path)
                self.assertIn('samples = math.max(1, samples)', block, path)
                self.assertIn('for s = 1, samples - 1 do', block, path)


if __name__ == "__main__":
    unittest.main()
