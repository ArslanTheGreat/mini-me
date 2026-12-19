"""NPC pass 23 round 04: TalkBox.stopWalk guards the TalkWalk attribute write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round04(unittest.TestCase):
    def test_stopwalk_talkwalk_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            stop = code[code.index("local function stopWalk"):code.index("local function giveWalkBack")]
            flat = " ".join(stop.split())
            self.assertIn('pcall(function() box:SetAttribute("TalkWalk", 0) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
local original = box.SetAttribute
box.SetAttribute = function(self, k, v)
  if k == "TalkWalk" then error("bad TalkWalk write") end
  return original(self, k, v)
end
local ok, err = pcall(function()
  talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
end)
box.SetAttribute = original
want(ok, "say survives a failing TalkWalk write: " .. tostring(err))
want(box.Visible == true, "box opens after a failed TalkWalk write")
want(hum.WalkSpeed == 0, "talking still stops the walk after a failed TalkWalk write")
print("PASS NPC PASS23 R4")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R4", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R4", out)


if __name__ == "__main__":
    unittest.main()
