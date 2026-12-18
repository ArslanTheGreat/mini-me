"""NPC pass 21 round 16: TownFolk.cacheDoors guards the descendant scan"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round16(unittest.TestCase):
    def test_cache_doors_scan_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function cacheDoors"):code.index("local function nearestDoorway")]
            self.assertIn("local okList, list = pcall(function()", block, path)
            self.assertIn("return workspace:GetDescendants()", block, path)
            self.assertIn('if not okList or type(list) ~= "table" then', block, path)
            self.assertIn("for _, d in ipairs(list) do", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
