"""NPC pass 27 round 06: NpcTalk.start guards creating, naming and attaching the new remote inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okMakeRemote = pcall(function() remote = Instance.new("RemoteEvent") remote.Name = NpcTalk.REMOTE remote.Parent = ReplicatedStorage end)', flat, path)
                self.assertIn('if not okMakeRemote then remote = nil end', flat, path)
                self.assertIn('remote = Instance.new("RemoteEvent")', block, path)
                self.assertIn('remote.Name = NpcTalk.REMOTE', block, path)
                self.assertIn('remote.Parent = ReplicatedStorage', block, path)


if __name__ == "__main__":
    unittest.main()
