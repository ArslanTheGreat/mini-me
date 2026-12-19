"""NPC pass 30 round 08: People eyesOf guards PersonFace attribute read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function eyesOf'):code.index('local function blinkEyes')]
                flat = " ".join(block.split())
                self.assertIn('local okStyle, style = pcall(function() local style = model:GetAttribute("PersonFace") return style end)', flat, path)
                self.assertIn('if not okStyle then style = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
