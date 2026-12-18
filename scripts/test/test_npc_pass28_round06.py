"""NPC pass 28 round 06: NpcTalk clickSpeak guards previous speaker lookups inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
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
                self.assertIn('local okPrevParent, prevAlive = pcall(function() return previous.who.Parent end)', flat, path)
                self.assertIn('local okOldFind, oldSaid = pcall(function() return previous.who:FindFirstChild("HG_LastLine") end)', flat, path)
                self.assertIn('if not okOldFind then oldSaid = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
