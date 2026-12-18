"""NPC pass 28 round 14: DeepWell.start guards GetState remote creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function DeepWell.start()'):]
                flat = " ".join(block.split())
                self.assertIn('local getState = nil local okGetState = pcall(function() getState = Instance.new("RemoteFunction") getState.Name = "GetState" getState.Parent = remotes end)', flat, path)
                self.assertIn('if not okGetState then getState = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
