"""NPC pass 27 round 17: TownFolk.start guards the pass cfg.loop condition inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('local okPass, passMatch = pcall(function() if (pass == 1) == (cfg.loop ~= nil) then return true end return false end)', flat, path)
                self.assertIn('if okPass and passMatch then', flat, path)
                self.assertIn('if (pass == 1) == (cfg.loop ~= nil) then', block, path)
                self.assertIn('if okPass and passMatch then', block, path)


if __name__ == "__main__":
    unittest.main()
