"""NPC pass 44 round 02: TalkBox.shortName guards the clipped name word boundary inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function shortName'):code.index('local function stopWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() cut = space end)', flat, path)
                self.assertIn('cut = space', block, path)
                self.assertIn('local cut = clipChars(one, MAX_NAME)', block, path)


if __name__ == "__main__":
    unittest.main()
