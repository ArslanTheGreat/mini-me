"""NPC pass 36 round 12: NpcTalk clickSpeak guards previous press read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okPrevious, previous = pcall(function() local previous = last[player] return previous end)', flat, path)
                self.assertIn('if not okPrevious then previous = nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
