"""NPC pass 22 round 19: DeepWell.pulse guards the portal child scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round19(unittest.TestCase):
    def test_pulse_portal_scan_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            flat = " ".join(block.split())
            self.assertIn("local okChildren, children = pcall(function() return portal:GetChildren() end)", flat, path)
            self.assertIn("if not okChildren or type(children) ~= \"table\" then children = {} end", flat, path)
            self.assertIn("for _, child in ipairs(children) do", flat, path)
            self.assertIn('if child.Name == "Ring stone" and okChild and isPart then', flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
