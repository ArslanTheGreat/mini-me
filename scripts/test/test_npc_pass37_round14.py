"""NPC pass 37 round 14: TownFolk.start guards the walker loop condition read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round14(unittest.TestCase):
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
                self.assertIn('local okLoopOn, isLoopOn = pcall(function() if cfg.loop and loopPath then return true end return false end)', flat, path)
                self.assertIn('if okLoopOn and isLoopOn then', flat, path)
                self.assertIn('if cfg.loop and loopPath then', block, path)
                self.assertIn('for _, wp in ipairs(loopPath) do', block, path)


if __name__ == "__main__":
    unittest.main()
