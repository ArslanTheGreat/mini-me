"""NPC pass 24 round 02: TalkBox.say guards the talk box attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.say'):code.index('local function tallEnough')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() box:SetAttribute("TalkOpen", true) box:SetAttribute("TalkLines", #shown) box:SetAttribute("TalkWho", who.Text) box:SetAttribute("TalkSpeaker", shownName) box:SetAttribute("TalkText", table.concat(shown, " | ")) end)', flat, path)
                self.assertIn('box:SetAttribute("TalkOpen", true)', block, path)
                self.assertIn('box:SetAttribute("TalkText", table.concat(shown, " | "))', block, path)
                self.assertLess(block.index('stopWalk()'), block.index('pcall(function()\n\t\tbox:SetAttribute("TalkOpen", true)'), path)


if __name__ == "__main__":
    unittest.main()
