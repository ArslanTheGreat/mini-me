"""NPC pass 22 round 06: TalkBox.say guards displayName and falls back to the plain shown name"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round06(unittest.TestCase):
    def test_say_display_name_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function TalkBox.say"):code.index("local function tallEnough")]
            flat = " ".join(block.split())
            self.assertIn("local okWho = pcall(function() who.Text = string.upper(HudLayout.displayName(shownName)) end)", flat, path)
            self.assertIn("if not okWho then pcall(function() who.Text = string.upper(shownName) end) end", flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
local original = HudLayout.displayName
HudLayout.displayName = function() error("bad display name") end
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box still opens when displayName fails")
want(who.Text == "MARLOW", "plain shown name fallback, got " .. tostring(who.Text))
want(box:GetAttribute("TalkWho") == "MARLOW", "TalkWho uses the fallback name")
HudLayout.displayName = original
print("PASS NPC PASS22 R6")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R6", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R6", out)


if __name__ == "__main__":
    unittest.main()
