"""NPC pass 23 round 18: TownFolk.cacheDoors guards the door Name read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round18(unittest.TestCase):
    def test_cachedoors_name_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            cache = code[code.index("local function cacheDoors"):code.index("local function nearestDoorway")]
            flat = " ".join(cache.split())
            self.assertIn("local okDoorName, rawName = pcall(function() local rawName = d.Name return rawName end)", flat, path)
            self.assertIn("if not okDoorName then rawName = nil end", flat, path)
            self.assertIn('if type(rawName) == "string" then', flat, path)
            self.assertIn("local rawName = d.Name", cache, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
