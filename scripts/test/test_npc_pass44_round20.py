"""NPC pass 44 round 20: DeepWell.pull guards finalizing the pull result inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() r.ok = true r.dust = p.dust end)', flat, path)
                self.assertIn('r.ok = true', block, path)
                self.assertIn('r.dust = p.dust', block, path)
                self.assertIn('return r', block, path)


if __name__ == "__main__":
    unittest.main()
