"""Pass 42 round 15: PickaxeJuiceClient.chips refuses a non-Color3 colour"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function chips(at: Vector3, colour: Color3)'):code.index('local away = Vector3.new')]
        guards = ['if typeof(colour) ~= "Color3" then', 'colour = profileNow().glow', 'chip.Color = colour']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('if typeof(colour) ~= "Color3" then', 'colour = profileNow().glow'), ('colour = profileNow().glow', 'chip.Color = colour')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
