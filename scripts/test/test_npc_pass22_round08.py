"""NPC pass 22 round 08: People.place guards the floor raycast and hit Position read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round08(unittest.TestCase):
    def test_place_raycast_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            flat = " ".join(block.split())
            self.assertIn("local okFloorHit, useHit, hitY = pcall(function() local hit = workspace:Raycast(Vector3.new(fx, fy + 6, fz), Vector3.new(0, -40, 0), params)", flat, path)
            self.assertIn("if okFloorHit and useHit and finite(hitY) then floorY = hitY end", flat, path)
            self.assertIn("math.abs(hit.Position.Y - fy) <= 4", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local model = People.build({
  id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Good spot to watch the Deep Well." },
})
model.Parent = { _children = {} }
local root = model:FindFirstChild("HumanoidRootPart")
workspace.Raycast = function() error("bad floor ray") end
People.place(model, CFrame.new(10, 5, 20))
want(math.abs(root.CFrame.Y - 8) < 0.001, "R6 feet still land on y=5 without a raycast, root got " .. tostring(root.CFrame.Y))
print("PASS NPC PASS22 R8")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS22 R8", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R8", out)


if __name__ == "__main__":
    unittest.main()
