"""NPC pass 22 round 16: NpcTalk.lastLineFor guards the HG_LastLine lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round16(unittest.TestCase):
    def test_last_line_lookup_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function lastLineFor"):code.index("local started = false")]
            flat = " ".join(block.split())
            self.assertIn('local okFind, said = pcall(function() local said = model:FindFirstChild("HG_LastLine") return said end)', flat, path)
            self.assertIn("if not okFind then said = nil end", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local original = marlow.FindFirstChild
marlow.FindFirstChild = function(self, name, recursive)
  if name == "HG_LastLine" then error("bad last line lookup") end
  return original(self, name, recursive)
end
local dressed = NpcTalk.start()
want(dressed == 1, "start still dresses the person, got " .. tostring(dressed))
local prompt = original(marlow, "HG_TalkPrompt")
want(prompt ~= nil, "prompt exists after a failed last line lookup")
local player = { Name = "Tester" }
prompt.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "prompt still talks after a failed last line lookup")
print("PASS NPC PASS22 R16")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS22 R16", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R16", out)


if __name__ == "__main__":
    unittest.main()
