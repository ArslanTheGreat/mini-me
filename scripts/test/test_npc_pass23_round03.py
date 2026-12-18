"""NPC pass 23 round 03: TalkBox.say guards box and catcher Visible writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round03(unittest.TestCase):
    def test_say_visibility_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            say = code[code.index("function TalkBox.say"):code.index("local function tallEnough")]
            flat = " ".join(say.split())
            self.assertIn("pcall(function() box.Visible = true end)", flat, path)
            self.assertIn("pcall(function() catcher.Visible = true end)", flat, path)
            self.assertLess(say.index("pcall(function()\n\t\tbox.Visible = true"), say.index('box:SetAttribute("TalkOpen", true)'), path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
skipped = nil
local mt = getmetatable(box)
local oldBox = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "Visible" and v == true then error("bad box show write") end
  return oldBox(t, k, v)
end
local cMt = getmetatable(catcher)
local oldCatcher = cMt.__newindex
cMt.__newindex = function(t, k, v)
  if k == "Visible" and v == true then error("bad catcher show write") end
  return oldCatcher(t, k, v)
end
rawset(box, "Visible", nil)
rawset(catcher, "Visible", nil)
local ok, err = pcall(function()
  talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
end)
want(ok, "say survives a failing visibility write: " .. tostring(err))
want(box:GetAttribute("TalkOpen") == true, "TalkOpen still set after a failed visibility write")
want(box:GetAttribute("TalkText") ~= "", "talk text still set after a failed visibility write")
print("PASS NPC PASS23 R3")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R3", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R3", out)


if __name__ == "__main__":
    unittest.main()
