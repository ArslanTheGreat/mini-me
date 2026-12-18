"""NPC pass 25 round 08: NpcTalk.start guards the stale prompt Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okGone, gone = pcall(function() if not prompt.Parent then return true end return false end)', flat, path)
                self.assertIn('if okGone and gone then wiredPrompts[prompt] = nil end', flat, path)
                self.assertIn('if not prompt.Parent then', block, path)
                self.assertIn('wiredPrompts[prompt] = nil', block, path)


if __name__ == "__main__":
    unittest.main()
