"""NPC pass 23 round 13: People.stand guards the stander root Anchored write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round13(unittest.TestCase):
    def test_stand_anchored_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("function People.sit")]
            flat = " ".join(stand.split())
            self.assertIn("if root then pcall(function() root.Anchored = true end) end", flat, path)
            self.assertIn("root.Anchored = true", stand, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local model = People.build({
  id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Good spot to watch the Deep Well." },
})
model.Parent = { _children = {} }
local root = model:FindFirstChild("HumanoidRootPart")
local mt = getmetatable(root)
local oldNew = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "Anchored" then error("bad anchored write") end
  return oldNew(t, k, v)
end
rawset(root, "Anchored", nil)
local ok, entry = pcall(function() return People.stand(model, CFrame.new(10, 5, 20)) end)
want(ok, "stand survives a failing Anchored write: " .. tostring(entry))
want(entry ~= nil, "stander entry is still returned")
print("PASS NPC PASS23 R13")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS23 R13", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R13", out)


if __name__ == "__main__":
    unittest.main()
