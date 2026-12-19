"""NPC pass 36 round 17: TalkBox.say guards stopWalk call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.say'):code.index('local function tallEnough')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() stopWalk() end)', flat, path)


if __name__ == "__main__":
    unittest.main()
