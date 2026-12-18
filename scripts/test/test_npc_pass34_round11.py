"""NPC pass 34 round 11: NpcTalk.nameFor guards titleName call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nameFor(model): string'):code.index('local function lastLineFor(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okTitle, titled = pcall(function() return titleName(label) end)', flat, path)
                self.assertIn('if okTitle and type(titled) == "string" and titled ~= "" then return titled end', flat, path)

if __name__ == "__main__":
    unittest.main()
