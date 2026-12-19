"""NPC pass 40 round 06: NpcTalk.attachClick guards the click detector store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function attachClick'):code.index('function NpcTalk.start')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() detector = found end)', flat, path)
                self.assertIn('detector = found', block, path)
                self.assertIn('if okClickIs and isClick then', block, path)


if __name__ == "__main__":
    unittest.main()
