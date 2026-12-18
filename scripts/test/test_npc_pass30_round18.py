"""NPC pass 30 round 18: TownFolk pathClear guards floorAt call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathClear'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okFy, fy = pcall(floorAt, %s, 20)' % ("cx, cz" if "cx, cz" in flat else "sx, sz"), flat, path)
                self.assertIn('if not okFy then fy = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
