"""NPC pass 22 round 09: People heartbeat guards the player HRP Position read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round09(unittest.TestCase):
    def test_heartbeat_player_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            flat = " ".join(beat.split())
            self.assertIn("local okPos, pos = pcall(function() local pos = hrp and hrp.Position return pos end)", flat, path)
            self.assertIn("if not okPos then pos = nil end", flat, path)
            self.assertLess(beat.index("if not isPart then"), beat.index("local pos = hrp and hrp.Position"), path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then
      local hrp = { IsA = function() return true end }
      setmetatable(hrp, { __index = function(_, k)
        if k == "Position" then error("bad player position") end
        return nil
      end })
      return hrp
    end
    return nil
  end } },
}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
fireHeartbeat(0.1)
want(entry.clock > 0, "walker still animates when a player Position read fails")
print("PASS NPC PASS22 R9")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS22 R9", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R9", out)


if __name__ == "__main__":
    unittest.main()
