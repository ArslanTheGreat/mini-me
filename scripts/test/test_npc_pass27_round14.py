"""NPC pass 27 round 14: People.build guards the person attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model:SetAttribute("PersonId", idText) local nameText = trimmed(cfg.name)', flat, path)
                self.assertIn('model:SetAttribute("PersonLine", table.concat(lines, " / ")) end)', flat, path)
                self.assertIn('model:SetAttribute("PersonId", idText)', block, path)
                self.assertIn('model:SetAttribute("PersonOutfit",', block, path)
                self.assertIn('model:SetAttribute("PersonLine", table.concat(lines, " / "))', block, path)


if __name__ == "__main__":
    unittest.main()
