"""NPC pass 35 round 18: TalkBox.watch guards timeout hide call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function watch'):code.index('local okWait = pcall(function()')]
                flat = " ".join(block.split())
                self.assertIn('if os.clock() > hideAt then pcall(function() TalkBox.hide() end) return end', flat, path)

if __name__ == "__main__":
    unittest.main()
