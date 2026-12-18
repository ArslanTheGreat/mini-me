"""NPC pass 35 round 05: TownFolk.start guards spot report print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('return TownFolk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[Folk] %s (%s) at %.0f,%.0f,%.0f clear %s nearest doorway %s %.0f studs rig R6", cfg.name, cfg.role, spot.X, spot.Y, spot.Z, tostring(clear), doorName, doorDist)) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
