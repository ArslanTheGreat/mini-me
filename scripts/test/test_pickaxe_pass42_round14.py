"""Pass 42 round 14: PickaxeJuiceClient.flash refuses a non-Color3 colour"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function flash(at: Vector3, colour: Color3)'):code.index('slot.tween = TweenService:Create(ball')]
        guards = ['if typeof(colour) ~= "Color3" then', 'colour = profileNow().glow', 'ball.Color = colour']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('if typeof(colour) ~= "Color3" then', 'colour = profileNow().glow'), ('colour = profileNow().glow', 'ball.Color = colour')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
