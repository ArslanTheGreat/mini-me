"""Map pass 20 round 2: DeepGate refuses a NaN or infinite arrival and clears gate cooldown on leave."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / "projects/hidden-gems/Server/Top/HG_DeepGate.luau"
class MapPass20Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.s = GATE.read_text(encoding="utf-8")
    def test_finite_arrival_position(self) -> None:
        self.assertIn("local function finitePosition(v)", self.s)
        self.assertIn("v.X == v.X and v.Y == v.Y and v.Z == v.Z", self.s)
        self.assertIn("math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge", self.s)
        self.assertIn("if not finitePosition(pos) then", self.s)
        self.assertLess(self.s.index("if not finitePosition(pos) then"), self.s.index("root.CFrame ="))
    def test_cooldown_clears_on_leave(self) -> None:
        block = self.s[self.s.index("Players.PlayerRemoving:Connect"):]
        self.assertIn("cooldown[player] = nil", block)
