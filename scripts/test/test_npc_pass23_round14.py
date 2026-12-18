"""NPC pass 23 round 14: People.walkLoop guards the initial MoveTo call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round14(unittest.TestCase):
    def test_walkloop_initial_moveto_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            flat = " ".join(walk.split())
            self.assertIn("pcall(function() humanoid:MoveTo(path[entry.index]) end)", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local model = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." },
})
model.Parent = { _children = {} }
local hum = model:FindFirstChildOfClass("Humanoid")
hum.MoveTo = function() error("bad initial move") end
local ok, entry = pcall(function()
  return People.walkLoop(model, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
end)
want(ok, "walkLoop survives a failing initial MoveTo: " .. tostring(entry))
want(entry ~= nil and entry.moving == true, "walker entry starts moving after a failed MoveTo")
print("PASS NPC PASS23 R14")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS23 R14", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R14", out)


if __name__ == "__main__":
    unittest.main()
