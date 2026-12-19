"""NPC pass 44 round 17: DeepWell.push guards the last dust total store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.lastDust = p.dust end)', flat, path)
                self.assertIn('p.lastDust = p.dust', block, path)
                self.assertIn('if type(before) ~= "number" or before ~= before or math.abs(before) == math.huge then', block, path)


if __name__ == "__main__":
    unittest.main()
