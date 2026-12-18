"""NPC pass 31 round 09: People blinkEyes guards eyes table check"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function blinkEyes'):code.index('local function faceOn')]
                flat = " ".join(block.split())
                self.assertIn('if type(eyes) ~= "table" or #eyes == 0 then', block, path)

if __name__ == "__main__":
    unittest.main()
