"""NPC pass 23 round 02: TalkBox.hide guards the talk box attribute clears inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round02(unittest.TestCase):
    def test_hide_attributes_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            flat = " ".join(hide.split())
            self.assertIn('pcall(function() box:SetAttribute("TalkOpen", false) box:SetAttribute("TalkLines", 0) box:SetAttribute("TalkWho", "") box:SetAttribute("TalkSpeaker", "") box:SetAttribute("TalkText", "") box:SetAttribute("TalkClear", false) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens")
local original = box.SetAttribute
box.SetAttribute = function(self, k, v)
  if k == "TalkOpen" or k == "TalkLines" or k == "TalkWho" or k == "TalkSpeaker" or k == "TalkText" or k == "TalkClear" then
    error("bad attribute write")
  end
  return original(self, k, v)
end
local ok, err = pcall(function() TalkBox.hide() end)
box.SetAttribute = original
want(ok, "hide survives a failing attribute clear: " .. tostring(err))
want(hum.WalkSpeed == 18, "walk speed returns after a failed attribute clear")
print("PASS NPC PASS23 R2")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R2", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R2", out)


if __name__ == "__main__":
    unittest.main()
