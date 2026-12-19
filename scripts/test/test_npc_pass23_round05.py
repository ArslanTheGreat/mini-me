"""NPC pass 23 round 05: TalkBox.giveWalkBack guards the TalkWalk restore write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round05(unittest.TestCase):
    def test_givewalkback_talkwalk_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            back = code[code.index("local function giveWalkBack"):code.index("function TalkBox.hide()")]
            flat = " ".join(back.split())
            self.assertIn('pcall(function() box:SetAttribute("TalkWalk", walk) end)', flat, path)
            self.assertIn('box:SetAttribute("TalkWalk", walk)', back, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(hum.WalkSpeed == 0, "talk stops the walk")
local original = box.SetAttribute
box.SetAttribute = function(self, k, v)
  if k == "TalkWalk" then error("bad TalkWalk restore") end
  return original(self, k, v)
end
local ok, err = pcall(function() TalkBox.hide() end)
box.SetAttribute = original
want(ok, "hide survives a failing TalkWalk restore write: " .. tostring(err))
want(hum.WalkSpeed == 18, "walk speed still returns after a failed TalkWalk restore write")
print("PASS NPC PASS23 R5")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R5", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R5", out)


if __name__ == "__main__":
    unittest.main()
