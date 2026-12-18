"""Pass 30 round 02: PickaxeSwing.detach refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.detach(_tool, character)"):code.index("local function measure(character, state, label: string)")]
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("PickaxeSwing.release(character)"))


if __name__ == "__main__":
    unittest.main()
