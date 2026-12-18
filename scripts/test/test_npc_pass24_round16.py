"""NPC pass 24 round 16: TownFolk.start guards the People.sit and People.walkLoop calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() People.sit(model, look * CFrame.new(0, -1.2, 0)) end)', flat, path)
                self.assertIn('pcall(function() People.walkLoop(model, loopPath, cfg.speed or 4.5) end)', flat, path)
                self.assertIn('People.sit(model, look * CFrame.new(0, -1.2, 0))', block, path)
                self.assertIn('People.walkLoop(model, loopPath, cfg.speed or 4.5)', block, path)


if __name__ == "__main__":
    unittest.main()
