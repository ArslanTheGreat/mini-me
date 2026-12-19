"""NPC pass 40 round 03: TalkBox.shortName guards the short name punctuation cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function shortName'):code.index('local function stopWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() one = string.gsub(one, "[,;:]+$", "") end)', flat, path)
                self.assertIn('one = string.gsub(one, "[,;:]+$", "")', block, path)
                self.assertIn('one = cut .. "..."', block, path)


if __name__ == "__main__":
    unittest.main()
