"""NPC pass 40 round 04: TalkBox.build guards the fallback close button call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() close = fallbackClose() end)', flat, path)
                self.assertIn('close = fallbackClose()', block, path)
                self.assertIn('local function fallbackClose()', block, path)


if __name__ == "__main__":
    unittest.main()
