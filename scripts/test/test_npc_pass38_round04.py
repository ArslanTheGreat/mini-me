"""NPC pass 38 round 04: TalkBox.place guards the viewport read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place()'):code.index('function TalkBox.say')]
                flat = " ".join(block.split())
                self.assertIn('local okVp, vp = pcall(viewport)', flat, path)
                self.assertIn('if not okVp then return end', flat, path)
                self.assertIn('local okVp, vp = pcall(viewport)', block, path)
                self.assertIn('local okRect, r = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
