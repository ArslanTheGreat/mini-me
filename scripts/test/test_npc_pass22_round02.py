"""NPC pass 22 round 02: TalkBox.hide guards clearing the speaker and row labels inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round02(unittest.TestCase):
    def test_hide_text_clear_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            flat = " ".join(hide.split())
            self.assertIn('if who then pcall(function() who.Text = "" end) end', flat, path)
            self.assertIn('for index = 1, MAX_LINES do pcall(function() rows[index].Text = "" end) end', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))


if __name__ == "__main__":
    unittest.main()
