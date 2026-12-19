"""NPC pass 40 round 04: TalkBox.shortName guards the clipped name trim inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function shortName'):code.index('function TalkBox.say')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() cut = string.gsub(cut, "%s+$", "") end)', flat, path)
                self.assertIn('cut = string.gsub(cut, "%s+$", "")', block, path)
                self.assertIn('cut = string.gsub(cut, "[,;:]+$", "")', block, path)


if __name__ == "__main__":
    unittest.main()
