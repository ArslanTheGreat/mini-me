"""NPC pass 31 round 11: TownFolk clearAt guards overlap params create and field write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clearAt'):code.index('local doors:')]
                flat = " ".join(block.split())
                self.assertIn('local okParams, params = pcall(function()', flat, path)
                self.assertIn('local params = OverlapParams.new()', flat, path)
                self.assertIn('if not okParams or not params then', flat, path)
                self.assertIn('pcall(function() params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {} end)', flat, path)
                self.assertIn('params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {}', block, path)

if __name__ == "__main__":
    unittest.main()
