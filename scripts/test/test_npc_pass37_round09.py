"""NPC pass 37 round 09: NpcTalk nameFor guards attr trim call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nameFor'):code.index('local function lastLineFor')]
                flat = " ".join(block.split())
                self.assertIn('local okShownAttr, shown = pcall(function() local shown = trim(attr) return shown end)', flat, path)
                self.assertIn('if not okShownAttr then shown = nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
