"""NPC pass 30 round 05: People faceOn guards mouth UICorner creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('local R6_BODY_PARTS')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() local c = Instance.new("UICorner") c.CornerRadius = UDim.new(1, 0) c.Parent = mouthFrame end)', flat, path)

if __name__ == "__main__":
    unittest.main()
