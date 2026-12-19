"""NPC pass 44 round 04: TalkBox.bindRemote guards the bound connection store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function bindRemote(event)'):code.index('local function watch()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() boundConnection = connection end)', flat, path)
                self.assertIn('boundConnection = connection', block, path)
                self.assertIn('if okConnect then', block, path)


if __name__ == "__main__":
    unittest.main()
