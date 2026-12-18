"""NPC pass 30 round 01: People faceOn guards eye Frame creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function faceOn'):code.index('local brow = Instance.new')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() local e = Instance.new("Frame")', flat, path)
                self.assertIn('e.Parent = gui eyeFrame = e end)', flat, path)

if __name__ == "__main__":
    unittest.main()
