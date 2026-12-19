"""NPC pass 40 round 02: TalkBox.shortName guards the clipped name punctuation cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round02(unittest.TestCase):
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
                self.assertIn('pcall(function() cut = string.gsub(cut, "[,;:]+$", "") end)', flat, path)
                self.assertIn('cut = string.gsub(cut, "[,;:]+$", "")', block, path)
                self.assertIn('if cut == "" then', block, path)


if __name__ == "__main__":
    unittest.main()
