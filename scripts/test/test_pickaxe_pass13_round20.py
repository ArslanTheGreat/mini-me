"""Pass 13 round 20: PickaxeCarry rebinds the death listener when the Humanoid changes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round20Test(unittest.TestCase):
    def test_humanoid_change_rebinds_died(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        self.assertIn("local function rebindDied(st)", code)
        helper = code[code.index("local function rebindDied(st)"):code.index("local function restore(st)")]
        self.assertIn('st.character:FindFirstChildOfClass("Humanoid")', helper)
        self.assertIn("disconnectDied(st)", helper)
        self.assertIn("hum.Died:Connect(function()", helper)
        self.assertIn("st.hum = hum", helper)
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("rebindDied(st)", fn)
        self.assertLess(fn.index("rebindDied(st)"), fn.index("local target = PickaxeCarry.targetFor"))


if __name__ == "__main__":
    unittest.main()
