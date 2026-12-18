"""NPC pass 26 round 01: TalkBox startup guards the HG_Talk remote WaitForChild inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okWait = pcall(function() remote = ReplicatedStorage:WaitForChild("HG_Talk", 30) end)', flat, path)
                self.assertIn('if not okWait then remote = nil end', flat, path)
                self.assertIn('remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)', block, path)
                self.assertIn('bindRemote(remote)', block, path)


if __name__ == "__main__":
    unittest.main()
