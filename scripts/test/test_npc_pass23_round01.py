"""NPC pass 23 round 01: TalkBox.hide guards box and catcher Visible writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round01(unittest.TestCase):
    def test_hide_visibility_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            flat = " ".join(hide.split())
            self.assertIn("if box then pcall(function() box.Visible = false end) end", flat, path)
            self.assertIn("if catcher then pcall(function() catcher.Visible = false end) end", flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens")
local mt = getmetatable(box)
local oldBox = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "Visible" and v == false then error("bad box hide write") end
  return oldBox(t, k, v)
end
local cMt = getmetatable(catcher)
local oldCatcher = cMt.__newindex
cMt.__newindex = function(t, k, v)
  if k == "Visible" and v == false then error("bad catcher hide write") end
  return oldCatcher(t, k, v)
end
rawset(box, "Visible", nil)
rawset(catcher, "Visible", nil)
local ok, err = pcall(function() TalkBox.hide() end)
want(ok, "hide survives a failing visibility write: " .. tostring(err))
want(hum.WalkSpeed == 18, "walk speed still returns after a failed hide visibility write")
print("PASS NPC PASS23 R1")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R1", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R1", out)


if __name__ == "__main__":
    unittest.main()
