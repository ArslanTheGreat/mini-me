"""NPC pass 40 round 05: NpcTalk.trim guards the whitespace trims inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function trim'):code.index('local function safeCount')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() one = string.gsub(one, "^%s+", "") one = string.gsub(one, "%s+$", "") end)', flat, path)
                self.assertIn('one = string.gsub(one, "^%s+", "")', block, path)
                self.assertIn('one = string.gsub(one, "%s+$", "")', block, path)


if __name__ == "__main__":
    unittest.main()
