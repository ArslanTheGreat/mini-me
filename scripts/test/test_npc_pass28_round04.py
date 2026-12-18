"""NPC pass 28 round 04: NpcTalk clickSpeak guards nameFor inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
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
                self.assertIn('local okShown, shown = pcall(function() return nameFor(model) end)', flat, path)
                self.assertIn('local shownName = if okShown and type(shown) == "string" and shown ~= "" then shown else NpcTalk.PROMPT', flat, path)

if __name__ == "__main__":
    unittest.main()
