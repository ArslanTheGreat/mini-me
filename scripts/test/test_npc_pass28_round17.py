"""NPC pass 28 round 17: DeepWell.start guards Reveal remote creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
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
                self.assertIn('local reveal = nil local okReveal = pcall(function() reveal = Instance.new("RemoteEvent") reveal.Name = "Reveal" reveal.Parent = remotes end)', flat, path)
                self.assertIn('if not okReveal then reveal = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
