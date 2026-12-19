"""NPC pass 38 round 12: People.place guards the R6 foot lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place'):code.index('local function untrack')]
                flat = " ".join(block.split())
                self.assertIn('local okFindFoot, foot = pcall(function() local foot = model:FindFirstChild("Left Leg") or model:FindFirstChild("Right Leg") or model:FindFirstChild("LeftFoot") or model:FindFirstChild("RightFoot") return foot end)', flat, path)
                self.assertIn('if not okFindFoot then foot = nil end', flat, path)
                self.assertIn('local foot = model:FindFirstChild("Left Leg") or model:FindFirstChild("Right Leg")', block, path)
                self.assertIn('local okFootPart, isFoot = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
