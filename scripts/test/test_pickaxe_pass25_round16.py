"""Pass 25 round 16: PhysicalMining.strike requires a BasePart root for its look fallback."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PhysicalMining.strike(player: Player, dir: Vector3?)'):code.index('local function ensureStarterRock(): boolean')]
        lines = [
        'if root and not root:IsA("BasePart") then',
        'root = nil',
        'aim = if root then (root :: BasePart).CFrame.LookVector else Vector3.new(0, 0, -1)',
        'local look = root and (root :: BasePart).CFrame.LookVector',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
