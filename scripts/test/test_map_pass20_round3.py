"""Map pass 20 round 3: Lost Meridian return pad must clear its cooldown after a failed teleport."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
RET = ROOT / "projects/hidden-gems/Server/Top/HG_ReturnToTown.luau"
class MapPass20Round3(unittest.TestCase):
    def test_failed_teleport_clears_cooldown_and_guards_restore(self) -> None:
        s = RET.read_text(encoding="utf-8")
        block = s[s.index("prompt.Triggered:Connect"):]
        fail = block[block.index("if not ok then"):]
        self.assertIn("last[player] = nil", fail)
        self.assertLess(fail.index("last[player] = nil"), fail.index("Return failed"))
        self.assertIn("if prompt.Parent then", fail)
        self.assertIn('prompt.ActionText = "Return to Wellmouth"', fail)
