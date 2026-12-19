"""Pass 25 round 15: MineLife Swing listener requires a BasePart hand part."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('swing.OnServerEvent:Connect'):code.index('print(string.format("[MineLife] swing at')]
        lines = [
        'local handPart = ch and (ch:FindFirstChild("Right Arm") or ch:FindFirstChild("HumanoidRootPart"))',
        'if handPart and not handPart:IsA("BasePart") then',
        'handPart = nil',
        'local spot = handPart and (handPart :: BasePart).Position or Vector3.new()',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
