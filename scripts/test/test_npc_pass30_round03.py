"""NPC pass 30 round 03: People faceOn guards brow Frame creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function faceOn'):code.index('local mouth = Instance.new')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() local brow = Instance.new("Frame")', flat, path)
                self.assertIn('brow.Parent = gui end)', flat, path)

if __name__ == "__main__":
    unittest.main()
