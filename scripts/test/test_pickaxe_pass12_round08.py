"""Pass 12 round 8: PickaxeCarry rejects a non-finite GripC0 attribute."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round08Test(unittest.TestCase):
    def test_grip_c0_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        self.assertIn("local function isFiniteNumber(n): boolean", code)
        self.assertIn("local function finiteCFrame(cf): boolean", code)
        self.assertIn("return cf:GetComponents()", code)
        attach = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn("local rest = if finiteCFrame(attr) then attr else nil", attach)
        resolve = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        self.assertIn("if finiteCFrame(attr) then", resolve)
        self.assertNotIn('typeof(attr) == "CFrame"', code)


if __name__ == "__main__":
    unittest.main()
