"""Pass 13 round 18: PickaxeCarry.attach requires a parented character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round18Test(unittest.TestCase):
    def test_attach_requires_parented_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn("if not character.Parent then", fn)
        self.assertIn("return nil", fn[fn.index("if not character.Parent then"):])
        self.assertLess(fn.index("if not character.Parent then"), fn.index("if tool.Parent ~= character then"))


if __name__ == "__main__":
    unittest.main()
