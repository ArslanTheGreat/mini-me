"""NPC pass 29 round 06: TalkBox watch guards panelOpen call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function watch()'):code.index('local okWait = pcall')]
                flat = " ".join(block.split())
                self.assertIn('local okPanel, panelShown = pcall(function() return panelOpen() end)', flat, path)
                self.assertIn('if okPanel and panelShown then', flat, path)

if __name__ == "__main__":
    unittest.main()
