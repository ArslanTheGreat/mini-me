"""NPC pass 34 round 20: TalkBox ready guards ready log print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local okHeartbeat = pcall(function()'):code.index('return TalkBox')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[TalkBox] ready: %d short lines of %d letters at most, %d px text, one shared close", MAX_LINES, MAX_LINE, TEXT)) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
