"""NPC pass 37 round 06: NpcTalk trigger guards previous press read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if not wiredPrompts[prompt] then'):code.rindex('if previous and previous.who and previous.who ~= model')]
                flat = " ".join(block.split())
                self.assertIn('local okPrevTrigger, previous = pcall(function() local previous = last[player] return previous end)', flat, path)
                self.assertIn('if not okPrevTrigger then previous = nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
