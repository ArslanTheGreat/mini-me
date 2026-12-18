"""NPC pass 21 round 15: TownFolk.clearAt guards the overlap query"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round15(unittest.TestCase):
    def test_clear_at_query_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clearAt"):code.index("local doors")]
            self.assertIn("local okBox, parts = pcall(function()", block, path)
            self.assertIn("return workspace:GetPartBoundsInBox(CFrame.new(x, y + 2.8, z), Vector3.new(4.2, 4.8, 4.2), params)", block, path)
            self.assertIn("if not okBox then", block, path)
            self.assertIn('if type(parts) ~= "table" then\n\t\treturn false\n\tend\n\tfor _, part in ipairs(parts) do', block, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
