"""NPC pass 24 round 18: DeepWell.pulse bumpLight guards the Brightness read and write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('local okRead, was = pcall(function() local was = item.Brightness return was end)', flat, path)
                self.assertIn('if not okRead then return end', flat, path)
                self.assertIn('pcall(function() item.Brightness = was + add end)', flat, path)
                self.assertIn('local was = item.Brightness', block, path)
                self.assertIn('if type(was) ~= "number" or was ~= was or math.abs(was) == math.huge then', block, path)
                self.assertLess(block.index('local was = item.Brightness'), block.index('item.Brightness = was + add'), path)


if __name__ == "__main__":
    unittest.main()
