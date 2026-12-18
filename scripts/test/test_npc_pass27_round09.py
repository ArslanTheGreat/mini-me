"""NPC pass 27 round 09: NpcTalk.start guards the duplicate and invalid child prompt destroys inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() child:Destroy() end)', flat, path)
                self.assertIn('if prompt == nil then prompt = child else pcall(function() child:Destroy() end) end', flat, path)
                self.assertIn('child:Destroy()', block, path)
                self.assertIn('local okChild, isChild = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
