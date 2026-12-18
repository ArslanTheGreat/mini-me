"""Pass 30 round 03: PickaxeSwing.stop refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.stop(character)"):code.index("function PickaxeSwing.length(_kind)")]
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("active[character] = nil"))


if __name__ == "__main__":
    unittest.main()
