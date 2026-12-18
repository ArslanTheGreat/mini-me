"""NPC pass 25 round 18: DeepWell.buildPortal guards the old portal lookup and destroy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round18(unittest.TestCase):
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
                self.assertIn('pcall(function() local old = workspace:FindFirstChild("DeepWellPortal") if old then old:Destroy() end end)', flat, path)
                self.assertIn('local old = workspace:FindFirstChild("DeepWellPortal")', block, path)
                self.assertIn('if old then old:Destroy() end', block, path)


if __name__ == "__main__":
    unittest.main()
