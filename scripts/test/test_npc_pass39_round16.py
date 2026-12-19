"""NPC pass 38 round 16: TownFolk.start guards the loop path and parts inserts inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(loopPath, Vector3.new(wp.X, y + 3.0, wp.Z)) table.insert(partsText, string.format("%.0f,%.0f,%.0f", wp.X, y, wp.Z)) end)', flat, path)
                self.assertIn('table.insert(loopPath, Vector3.new(wp.X, y + 3.0, wp.Z))', block, path)
                self.assertIn('table.insert(partsText, string.format("%.0f,%.0f,%.0f", wp.X, y, wp.Z))', block, path)


if __name__ == "__main__":
    unittest.main()
