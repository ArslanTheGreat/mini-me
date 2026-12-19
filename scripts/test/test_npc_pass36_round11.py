"""NPC pass 36 round 11: NpcTalk clickSpeak guards now clock read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okNow, now = pcall(function() local now = os.clock() return now end)', flat, path)
                self.assertIn('if not okNow then now = 0 end', flat, path)


if __name__ == "__main__":
    unittest.main()
