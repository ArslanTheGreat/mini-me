"""NPC pass 30 round 02: People faceOn guards eye UICorner creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function faceOn'):code.index('local brow = Instance.new')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() local c = Instance.new("UICorner") c.CornerRadius = UDim.new(1, 0) c.Parent = eyeFrame end)', flat, path)

if __name__ == "__main__":
    unittest.main()
