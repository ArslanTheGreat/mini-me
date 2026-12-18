"""NPC pass 28 round 18: DeepWell.start guards Ready remote creation and bails on missing remote"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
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
                self.assertIn('local ready = nil local okReady = pcall(function() ready = Instance.new("RemoteEvent") ready.Name = "Ready" ready.Parent = remotes end)', flat, path)
                self.assertIn('if not okReady then ready = nil end', flat, path)
                self.assertIn('if not (remotes and getState and pull and open and reveal and ready) then', flat, path)
                self.assertIn('return nil', block, path)

if __name__ == "__main__":
    unittest.main()
