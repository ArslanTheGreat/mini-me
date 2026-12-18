"""NPC pass 33 round 19: TalkBox build guards row cleanup branch inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() if not okRow then rows[index] = nil end end)', flat, path)
                self.assertIn('if not okRow then rows[index] = nil end', block, path)

if __name__ == "__main__":
    unittest.main()
