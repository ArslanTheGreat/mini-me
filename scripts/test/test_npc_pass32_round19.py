"""NPC pass 32 round 19: TalkBox.hide guards giveWalkBack call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.hide'):code.index('local function build')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() giveWalkBack() end)', flat, path)
                self.assertIn('giveWalkBack()', block, path)

if __name__ == "__main__":
    unittest.main()
