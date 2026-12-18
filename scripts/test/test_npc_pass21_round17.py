"""NPC pass 21 round 17: DeepWell.cheer ignores non-string ids and guards the attribute write"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round17(unittest.TestCase):
    def test_cheer_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            cheer = code[code.index("function DeepWell.cheer"):code.index("function DeepWell.start")]
            self.assertIn('if type(girlId) ~= "string" then', cheer, path)
            self.assertIn("if model and model.Parent then", cheer, path)
            self.assertIn("pcall(function()", cheer, path)
            self.assertIn('model:SetAttribute("CheerUntil", os.clock() + 3.5)', cheer, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
