"""NPC pass 37 round 17: DeepWell.buildPortal guards the sign posts, board, sign text and sign light build inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal(): Model'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('local okSign = pcall(function() for _, side in ipairs({ -1, 1 }) do part(model, "Sign post"', flat, path)
                self.assertIn('local board = part(model, "Sign board"', flat, path)
                self.assertIn('signLight.Shadows = false signLight.Enabled = true signLight.Parent = board end)', flat, path)
                self.assertIn('label.Text = "DEEP WELL"', block, path)
                self.assertIn('signLight.Parent = board', block, path)


if __name__ == "__main__":
    unittest.main()
