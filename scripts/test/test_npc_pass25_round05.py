"""NPC pass 25 round 05: NpcTalk.isPerson guards the PersonName attribute reads inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function isPerson'):code.index('local function titleName')]
                flat = " ".join(block.split())
                self.assertIn('local okAttr, attrName = pcall(function() local attrName = model:GetAttribute("PersonName") return attrName end)', flat, path)
                self.assertIn('if not okAttr then attrName = nil end', flat, path)
                self.assertIn('local okOutsideName, outsideWithoutName = pcall(function() if model:GetAttribute("PersonName") == nil and not inTownFolk(model) then return true end return false end)', flat, path)
                self.assertIn('if not okOutsideName then return false end', flat, path)
                self.assertIn('local attrName = model:GetAttribute("PersonName")', block, path)
                self.assertIn('local blankName = type(attrName) == "string" and attrName ~= "" and trim(attrName) == ""', block, path)
                self.assertIn('if model:GetAttribute("PersonName") == nil and not inTownFolk(model) then', block, path)


if __name__ == "__main__":
    unittest.main()
