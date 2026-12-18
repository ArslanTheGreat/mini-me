"""Map pass 22 round 19: HG_Hollow_Sway tweens a non-BasePart SwayRoot and keeps tweening after the root is destroyed."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
SWAY = ROOT / 'projects/hidden-gems/Server/Top/HG_Hollow_Sway.luau'
class MapPass22Round19(unittest.TestCase):
    def test_sway_root_class_and_parent_loop(self) -> None:
        s = SWAY.read_text(encoding="utf-8")
        self.assertIn('if root and root:IsA("BasePart") then', s)
        self.assertIn('while root.Parent do', s)
