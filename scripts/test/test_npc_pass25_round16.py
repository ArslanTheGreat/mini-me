"""NPC pass 25 round 16: TownFolk.start guards the safeLook X and Z field reads inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okLook, lookX, lookZ = pcall(function() local lookX = safeLook and safeLook.X local lookZ = safeLook and safeLook.Z return lookX, lookZ end)', flat, path)
                self.assertIn('if not okLook then lookX, lookZ = nil, nil end', flat, path)
                self.assertIn('local lookX = safeLook and safeLook.X', block, path)
                self.assertIn('local lookZ = safeLook and safeLook.Z', block, path)
                self.assertIn('local safeLook = if type(cfg.look) == "table" then cfg.look else nil', block, path)


if __name__ == "__main__":
    unittest.main()
