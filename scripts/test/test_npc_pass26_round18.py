"""NPC pass 26 round 18: DeepWell.spawnGirls guards the old DeepWellGirls folder lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round18(unittest.TestCase):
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
                self.assertIn('local okFindOld, old = pcall(function() local old = workspace:FindFirstChild("DeepWellGirls") return old end)', flat, path)
                self.assertIn('if not okFindOld then old = nil end', flat, path)
                self.assertIn('local old = workspace:FindFirstChild("DeepWellGirls")', block, path)
                self.assertIn('old:Destroy()', block, path)


if __name__ == "__main__":
    unittest.main()
