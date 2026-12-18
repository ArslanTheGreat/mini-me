"""NPC pass 28 round 05: NpcTalk clickSpeak guards lastLineFor inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okSaid, said = pcall(function() return lastLineFor(model) end)', flat, path)
                self.assertIn('if not okSaid then said = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
