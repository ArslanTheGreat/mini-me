"""NPC pass 22 round 18: TownFolk.start guards the holder descendant count scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round18(unittest.TestCase):
    def test_start_holder_scan_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):code.index("TownFolk.FOLK = FOLK")]
            block = start[start.index("local humans = 0"):]
            flat = " ".join(block.split())
            self.assertIn("local okList, list = pcall(function() return holder:GetDescendants() end)", flat, path)
            self.assertIn("if not okList or type(list) ~= \"table\" then list = {} end", flat, path)
            self.assertIn("for _, d in ipairs(list) do", flat, path)
            self.assertIn("humans, #list))", flat, path)
            self.assertIn("local okHuman, isHuman = pcall(function() return d:IsA(\"Humanoid\") end)", flat, path)
            self.assertNotIn("#holder:GetDescendants()", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
