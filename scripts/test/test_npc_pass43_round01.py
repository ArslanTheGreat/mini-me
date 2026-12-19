"""NPC pass 40 round 01: TalkBox.short guards the period suffix append inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function short('):code.index('local function shortName')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() one = one .. "." end)', flat, path)
                self.assertIn('one = one .. "."', block, path)
                self.assertIn('if one ~= "" and not string.match(one, "[%.%!%?]$") then', block, path)


if __name__ == "__main__":
    unittest.main()
