"""Pass 18 round 1: PickaxeCarry refuses a Handle with a non-finite Transparency."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round01Test(unittest.TestCase):
    def test_carry_rejects_non_finite_transparency(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        target = code[code.index("function PickaxeCarry.targetFor"):code.index("local state = nil")]
        attach = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        old = "if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then"
        decl = "local visT, visM = handle.Transparency, handle.LocalTransparencyModifier"
        guard = 'if type(visT) ~= "number" or visT ~= visT or type(visM) ~= "number" or visM ~= visM then'
        for fn, ret in ((target, "return 0"), (attach, "return nil")):
            self.assertIn(old, fn)
            self.assertIn(decl, fn)
            self.assertIn(guard, fn)
            self.assertLess(fn.index(old), fn.index(decl))
            self.assertLess(fn.index(decl), fn.index(guard))
            after = fn[fn.index(guard):]
            self.assertIn(ret, after)
        self.assertLess(target.index(guard), target.index('local hum = character:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(attach.index(guard), attach.index('local attr = tool:GetAttribute("GripC0")'))


if __name__ == "__main__":
    unittest.main()
