"""NPC pass 40 round 05: NpcTalk.clipLine guards the period suffix append inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clipLine'):code.index('local function customLinesFor')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() line = line .. "." end)', flat, path)
                self.assertIn('line = line .. "."', block, path)
                self.assertIn('if not string.match(line, "[%.%!%?]$") then', block, path)


if __name__ == "__main__":
    unittest.main()
