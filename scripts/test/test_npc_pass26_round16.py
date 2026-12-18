"""NPC pass 26 round 16: TownFolk.start guards the cfg.x and cfg.z reads inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round16(unittest.TestCase):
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
                self.assertIn('local okXZ, x, z = pcall(function() local x, z = cfg.x, cfg.z return x, z end)', flat, path)
                self.assertIn('if not okXZ then continue end', flat, path)
                self.assertIn('local x, z = cfg.x, cfg.z', block, path)
                self.assertIn('local floorY = nil', block, path)


if __name__ == "__main__":
    unittest.main()
