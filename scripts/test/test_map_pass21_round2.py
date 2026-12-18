"""Map pass 21 round 2: DeepGate.send uses HumanoidRootPart as a BasePart without checking its class."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / "projects/hidden-gems/Server/Top/HG_DeepGate.luau"
class MapPass21Round2(unittest.TestCase):
    def test_root_class_checked(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('if not (root and root:IsA("BasePart") and humanoid and humanoid.Health > 0) then', s)
