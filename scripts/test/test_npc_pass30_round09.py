"""NPC pass 30 round 09: TalkBox watch guards bindRemote(live) call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local okLive'):code.index('local okOpen, open = pcall')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() bindRemote(live) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
