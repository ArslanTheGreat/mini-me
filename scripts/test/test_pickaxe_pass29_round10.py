"""Pass 29 round 10: PickaxeJuice.profile refuses a non-number, non-string pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.profile(pick): any"):code.index("function PickaxeJuice.windowFrames")]
        guard = 'if type(pick) ~= "number" and type(pick) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(pick)"))
        self.assertIn("pick = 1", fn[fn.index(guard):fn.index("local n = tonumber(pick)")])


if __name__ == "__main__":
    unittest.main()
