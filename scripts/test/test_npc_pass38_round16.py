"""NPC pass 38 round 16: TalkBox.say guards empty lines hide call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.say'):code.index('local function tallEnough')]
                flat = " ".join(block.split())
                self.assertIn('if type(lines) ~= "table" or #lines == 0 then quietClose = true pcall(function() TalkBox.hide() end) quietClose = false return end', flat, path)


if __name__ == "__main__":
    unittest.main()
