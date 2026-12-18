"""NPC pass 22 round 10: People.blinkEyes guards the eye frame Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round10(unittest.TestCase):
    def test_blink_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            blink = code[code.index("local function blinkEyes"):code.index("local function faceOn")]
            flat = " ".join(blink.split())
            self.assertIn("local okEye, alive = pcall(function() if eye.frame and eye.frame.Parent then return true end return false end)", flat, path)
            self.assertIn("if okEye and alive then", flat, path)
            self.assertIn("if eye.frame and eye.frame.Parent then", blink, path)
            self.assertIn("eye.frame.Size = UDim2.fromScale(w, if shut then 0.02 else h)", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))


if __name__ == "__main__":
    unittest.main()
