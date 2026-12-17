"""Pass 12 round 18: PickaxeCarry clears the carry when the Humanoid dies."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round18Test(unittest.TestCase):
    def test_death_clears_carry_state(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        self.assertIn("local function disconnectDied(st)", code)
        attach = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn('local hum = character:FindFirstChildOfClass("Humanoid")', attach)
        self.assertIn("hum.Died:Connect(function()", attach)
        self.assertIn("PickaxeCarry.detach(tool, character)", attach)
        detach = code[code.index("function PickaxeCarry.detach"):code.index("function PickaxeCarry.reset")]
        self.assertIn("disconnectDied(st)", detach)
        reset = code[code.index("function PickaxeCarry.reset()"):code.index("local player = Players.LocalPlayer")]
        self.assertIn("disconnectDied(st)", reset)


if __name__ == "__main__":
    unittest.main()
