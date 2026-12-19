"""NPC pass 21 round 14: TownFolk.floorAt guards the floor raycast"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round14(unittest.TestCase):
    def test_floor_at_raycast_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function floorAt"):code.index("local function clearAt")]
            self.assertIn("local okRay, hit = pcall(function()", block, path)
            self.assertIn("return workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -60, 0), params)", block, path)
            self.assertIn("if not okRay then", block, path)
            self.assertIn("if not hit then", block, path)
            self.assertIn('local folkFolder = workspace:FindFirstChild("TownFolk")', block, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
