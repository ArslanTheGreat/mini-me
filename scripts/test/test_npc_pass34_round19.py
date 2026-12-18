"""NPC pass 34 round 19: TalkBox.watch guards place call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round19(unittest.TestCase):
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
                self.assertIn('pcall(function() place() end)', flat, path)

if __name__ == "__main__":
    unittest.main()
