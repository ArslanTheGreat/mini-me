"""Pass 10 round 11: PickaxeJuiceClient late pooled flash, chip and number timers skip destroyed parts."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round11Test(unittest.TestCase):
    def test_late_pool_timers_guard_parents(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        flash = code[code.index("local function flash(at: Vector3, colour: Color3)"):code.index("local function chips(at: Vector3, colour: Color3)")]
        chips = code[code.index("local function chips(at: Vector3, colour: Color3)"):code.index("local hitSoundRoot = nil")]
        number = code[code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)"):code.index("local function bannerWidth()")]
        self.assertIn("if slot.token == token and ball and ball.Parent then", flash)
        self.assertLess(flash.index("if slot.token == token and ball and ball.Parent then"), flash.index("ball.Transparency = 1"))
        self.assertIn("if slot.token == token and chip and chip.Parent then", chips)
        self.assertLess(chips.index("if slot.token == token and chip and chip.Parent then"), chips.index("chip.Transparency = 1"))
        self.assertIn("if slot.token == token and host and host.Parent then", number)
        self.assertLess(number.index("if slot.token == token and host and host.Parent then"), number.index("host.CFrame = PARK"))
        self.assertIn("if slot.billboard and slot.billboard.Parent then", number)
        self.assertLess(number.index("if slot.billboard and slot.billboard.Parent then"), number.index("slot.billboard.Enabled = false"))


if __name__ == "__main__":
    unittest.main()
