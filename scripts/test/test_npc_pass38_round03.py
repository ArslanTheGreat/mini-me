"""NPC pass 38 round 03: TalkBox.build guards the speaker rule failure warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[TalkBox] who rule failed") end)', flat, path)
                self.assertIn('warn("[TalkBox] who rule failed")', block, path)
                self.assertIn('if not okRule then', block, path)


if __name__ == "__main__":
    unittest.main()
