"""NPC pass 27 round 16: TownFolk.start guards the cacheDoors call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() cacheDoors() end) local occupied = { { x = 4000, z = 812 } }', flat, path)
                self.assertIn('cacheDoors()', block, path)
                self.assertIn('local occupied = { { x = 4000, z = 812 } }', block, path)


if __name__ == "__main__":
    unittest.main()
