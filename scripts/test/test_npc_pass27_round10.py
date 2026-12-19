"""NPC pass 27 round 10: NpcTalk.start guards the reattached nested prompt Parent check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okReattach, reattached = pcall(function() return d.Parent == model end)', flat, path)
                self.assertIn('if okReattach and reattached then', flat, path)
                self.assertIn('return d.Parent == model', block, path)
                self.assertIn('d.Parent = model', block, path)


if __name__ == "__main__":
    unittest.main()
