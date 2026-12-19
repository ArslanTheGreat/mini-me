"""NPC pass 20 round 18: TalkBox exposes and clears the raw speaker name"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round18(unittest.TestCase):
    def test_talk_speaker_attribute_is_set_and_cleared(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            say = code[code.index("function TalkBox.say"):code.index("UserInputService.InputBegan")]
            self.assertIn('box:SetAttribute("TalkSpeaker", "")', hide, path)
            self.assertIn('box:SetAttribute("TalkSpeaker", shownName)', say, path)
            self.assertIn('box:SetAttribute("TalkWho", who.Text)', say, path)


if __name__ == "__main__":
    unittest.main()
