"""NPC pass 25 round 12: People.stand guards the PersonArea and PersonRole attribute reads inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okArea, area = pcall(function() local area = model:GetAttribute("PersonArea") return area end)', flat, path)
                self.assertIn('if not okArea then area = nil end', flat, path)
                self.assertIn('local okRole, role = pcall(function() local role = model:GetAttribute("PersonRole") return role end)', flat, path)
                self.assertIn('if not okRole then role = nil end', flat, path)
                self.assertIn('local area = model:GetAttribute("PersonArea")', block, path)
                self.assertIn('if area == "street" then', block, path)
                self.assertIn('local role = model:GetAttribute("PersonRole")', block, path)
                self.assertIn('if role == "sit" then', block, path)


if __name__ == "__main__":
    unittest.main()
