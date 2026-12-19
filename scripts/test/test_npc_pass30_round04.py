"""NPC pass 30 round 04: People faceOn guards mouth Frame creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('local R6_BODY_PARTS')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() local mouth = Instance.new("Frame")', flat, path)
                self.assertIn('mouth.Parent = gui mouthFrame = mouth end)', flat, path)

if __name__ == "__main__":
    unittest.main()
