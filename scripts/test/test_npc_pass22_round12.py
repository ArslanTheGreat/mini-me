"""NPC pass 22 round 12: People heartbeat guards every walker MoveTo call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round12(unittest.TestCase):
    def test_heartbeat_moveto_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):code.index("People.tracked = tracked")]
            self.assertGreaterEqual(beat.count("entry.humanoid:MoveTo(anchor)"), 2, path)
            lines = code.splitlines()
            start = next(i for i, line in enumerate(lines) if "RunService.Heartbeat:Connect" in line)
            for i in range(start, len(lines)):
                if "entry.humanoid:MoveTo(" in lines[i]:
                    j = i - 1
                    while j >= 0 and not lines[j].strip():
                        j -= 1
                    self.assertEqual("pcall(function()", lines[j].strip(), path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
walker:SetAttribute("HG_TalkHold", 1000000)
local hum = walker:FindFirstChildOfClass("Humanoid")
hum.MoveTo = function() error("bad move") end
fireHeartbeat(0.1)
want(entry.clock > 0, "walker still animates when MoveTo fails")
print("PASS NPC PASS22 R12")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS22 R12", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R12", out)


if __name__ == "__main__":
    unittest.main()
