"""NPC pass 40 round 14: TownFolk.start guards the walker loop spot copy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() x, z = sx, sz end)', flat, path)
                self.assertIn('x, z = sx, sz', block, path)
                self.assertIn('if not sx then', block, path)


if __name__ == "__main__":
    unittest.main()
