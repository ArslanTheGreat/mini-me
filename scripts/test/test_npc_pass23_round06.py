"""NPC pass 23 round 06: TalkBox.watch guards the TalkClear attribute write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round06(unittest.TestCase):
    def test_watch_talkclear_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            watch = code[code.index("local function watch()"):code.index("remote = ReplicatedStorage:WaitForChild")]
            flat = " ".join(watch.split())
            self.assertIn('pcall(function() box:SetAttribute("TalkClear", clear) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens")
local original = box.SetAttribute
box.SetAttribute = function(self, k, v)
  if k == "TalkClear" then error("bad TalkClear write") end
  return original(self, k, v)
end
local ok, err = pcall(function() heartbeat:Fire() end)
box.SetAttribute = original
want(ok, "watch survives a failing TalkClear write: " .. tostring(err))
want(box.Visible == true, "box stays open after a failed TalkClear write")
print("PASS NPC PASS23 R6")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS23 R6", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R6", out)


if __name__ == "__main__":
    unittest.main()
