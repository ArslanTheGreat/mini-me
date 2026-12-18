"""Map audit pass 39 round 16: watchArrival arrived rejects non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass39Round16(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function arrived(char: Model)'):s.index('player.CharacterAdded:Connect(arrived)', s.index('local function arrived(char: Model)'))]
            self.assertIn('if typeof(char) ~= "Instance" then\n\t\t\treturn\n\t\tend', block, str(p))
            self.assertLess(block.index('if typeof(char) ~= "Instance" then\n\t\t\treturn\n\t\tend'), block.index('local root = char:FindFirstChild("HumanoidRootPart")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
