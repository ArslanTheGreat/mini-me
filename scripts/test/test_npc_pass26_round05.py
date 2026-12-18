"""NPC pass 26 round 05: NpcTalk.isPerson guards the Humanoid lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function isPerson'):code.index('local function titleName')]
                flat = " ".join(block.split())
                self.assertIn('local okHuman, hasHuman = pcall(function() if not okModel or not isModel or not model:FindFirstChildOfClass("Humanoid") then return false end return true end)', flat, path)
                self.assertIn('if not okHuman or not hasHuman then return false end', flat, path)
                self.assertIn('if not okModel or not isModel or not model:FindFirstChildOfClass("Humanoid") then', block, path)
                self.assertIn('if type(model.Name) ~= "string" then', block, path)


if __name__ == "__main__":
    unittest.main()
