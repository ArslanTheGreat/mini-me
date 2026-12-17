"""Pass 19 round 2: PickaxeCarry finds the HGGrip joint on Right Arm when the grip parents it there."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round02Test(unittest.TestCase):
    def test_carry_finds_hggrip_on_handle_or_right_arm(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        resolve = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step(dt)")]
        attach = code[code.index("function PickaxeCarry.attach(tool, character)"):code.index("function PickaxeCarry.detach(tool, character)")]
        r_lookup = 'local joint = handle:FindFirstChild("HGGrip") or arm:FindFirstChild("HGGrip")'
        a_arm = 'local arm = character:FindFirstChild("Right Arm")'
        a_fallback = "if not joint and arm then"
        a_assign = 'joint = arm:FindFirstChild("HGGrip")'
        part1 = "if not joint or not joint:IsA(\"Motor6D\") or joint.Part1 ~= handle then"
        self.assertIn(r_lookup, resolve)
        self.assertIn(a_arm, attach)
        self.assertIn(a_fallback, attach)
        self.assertIn(a_assign, attach)
        self.assertIn(part1, attach)
        self.assertLess(attach.index(a_arm), attach.index('local joint = handle:FindFirstChild("HGGrip")'))
        self.assertLess(attach.index(a_fallback), attach.index(a_assign))
        self.assertLess(attach.index(a_assign), attach.index(part1))


if __name__ == "__main__":
    unittest.main()
