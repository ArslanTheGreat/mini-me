"""NPC pass 35 round 19: TalkBox.watch guards humanoid change hide call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function watch'):code.index('local okWait = pcall(function()')]
                flat = " ".join(block.split())
                self.assertIn('if savedHumanoid and savedHumanoid ~= hum then pcall(function() TalkBox.hide() end) return end', flat, path)

if __name__ == "__main__":
    unittest.main()
