"""NPC pass 40 round 16: TownFolk.start guards the fallback look target copy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round16(unittest.TestCase):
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
                self.assertIn('pcall(function() lookX, lookZ = x - 1, z end)', flat, path)
                self.assertIn('lookX, lookZ = x - 1, z', block, path)
                self.assertIn('or math.abs(lookX) == math.huge or math.abs(lookZ) == math.huge then', block, path)


if __name__ == "__main__":
    unittest.main()
