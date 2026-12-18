"""Map pass 21 round 16: Guidance casts HumanoidRootPart/PrimaryPart to BasePart without checking the class."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/Guidance.luau"
MAP = ROOT / "projects/hidden-gems/Server/Guidance.luau"
class MapPass21Round16(unittest.TestCase):
    def test_root_class_checked_before_position(self) -> None:
        guard = 'if not (root and root:IsA("BasePart")) then root = nil end'
        line = 'local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)'
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertGreaterEqual(s.count(guard), 1, str(path))
            self.assertIn('if root and root:IsA("BasePart") then', s, str(path))
            self.assertIn("local rootY = nil", s, str(path))
            self.assertGreaterEqual(s.count(line), 2, str(path))
