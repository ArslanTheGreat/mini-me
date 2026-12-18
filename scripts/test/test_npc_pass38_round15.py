"""NPC pass 38 round 15: TownFolk.start guards the blocked-loop fallback no floor print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('if not floorY then pcall(function() print(string.format("[Folk] %s skipped: no floor", cfg.name)) end) continue end', flat, path)
                self.assertIn('print(string.format("[Folk] %s skipped: no floor", cfg.name))', block, path)
                self.assertIn('local okFloorY, floorYNow = pcall(floorAt, x, z, 20)', block, path)


if __name__ == "__main__":
    unittest.main()
