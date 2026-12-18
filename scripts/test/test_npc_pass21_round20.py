"""NPC pass 21 round 20: DeepWell.buildGirl sanitizes stored girl attributes to strings"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round20(unittest.TestCase):
    def test_build_girl_attributes_sanitized(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn('if type(girl.name) == "string" and girl.name ~= "" then girl.name else girl.id', build, path)
            self.assertIn('if type(girl.line) == "string" then girl.line else ""', build, path)
            self.assertIn('if type(girl.role) == "string" then girl.role else ""', build, path)
            self.assertIn('model:SetAttribute("GirlName", girlName)', build, path)
            self.assertIn('model:SetAttribute("GirlLine", girlLine)', build, path)
            self.assertIn('model:SetAttribute("GirlRole", girlRole)', build, path)
            self.assertNotIn('model:SetAttribute("GirlName", girl.name)', build, path)
            self.assertNotIn('model:SetAttribute("GirlLine", girl.line)', build, path)
            self.assertNotIn('model:SetAttribute("GirlRole", girl.role)', build, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
