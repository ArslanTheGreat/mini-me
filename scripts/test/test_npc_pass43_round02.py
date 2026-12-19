"""NPC pass 40 round 02: TalkBox.bindRemote guards the old connection clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function bindRemote(event)'):code.index('local function watch()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() boundConnection = nil end)', flat, path)
                self.assertIn('boundConnection = nil', block, path)
                self.assertIn('remote = event', block, path)


if __name__ == "__main__":
    unittest.main()
