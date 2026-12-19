"""NPC pass 44 round 07: NpcTalk.attachClick guards the detector fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() detector = nil end)', flat, path)
                self.assertIn('detector = nil', block, path)
                self.assertIn('if not okMake then', block, path)


if __name__ == "__main__":
    unittest.main()
