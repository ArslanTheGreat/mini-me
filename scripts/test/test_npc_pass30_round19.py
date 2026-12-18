"""NPC pass 30 round 19: TownFolk start guards floorY floorAt calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local y = floorAt(wp.X, wp.Z, 20)'):code.index('local look = CFrame.lookAt')]
                flat = " ".join(block.split())
                self.assertEqual(flat.count('local okFloorY, floorYNow = pcall(floorAt, x, z, 20)'), 3, path)
                self.assertEqual(flat.count('floorY = if okFloorY then floorYNow else nil'), 3, path)

if __name__ == "__main__":
    unittest.main()
