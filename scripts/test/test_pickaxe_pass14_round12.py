"""Pass 14 round 12: PickaxeSwing.attach requires a parented character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round12Test(unittest.TestCase):
    def test_swing_attach_requires_parented_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        guard = "if not character.Parent then"
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("if tool.Parent ~= character then"))


if __name__ == "__main__":
    unittest.main()
