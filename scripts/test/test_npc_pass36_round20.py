"""NPC pass 36 round 20: DeepWell.buildGirl guards the girl model Name write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildGirl'):code.index('DeepWell.girls = {}')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model.Name = "Girl_" .. girl.id end)', flat, path)
                self.assertIn('model.Name = "Girl_" .. girl.id', block, path)


if __name__ == "__main__":
    unittest.main()
