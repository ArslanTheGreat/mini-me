"""NPC pass 38 round 10: NpcTalk.start guards the orphan prompt insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(orphans, item) end)', flat, path)
                self.assertIn('if parent and not isPerson(parent) then', flat, path)
                self.assertIn('table.insert(orphans, item)', block, path)


if __name__ == "__main__":
    unittest.main()
