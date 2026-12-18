"""Pass 30 round 01: PickaxeSwing.flatAimYaw refuses non-number aim components."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.flatAimYaw(aim): number?"):code.index("function PickaxeSwing.faceAim(character, aim): boolean")]
        guard = '(type(aim.X) ~= "number" and type(aim.X) ~= "string") or (type(aim.Z) ~= "number" and type(aim.Z) ~= "string")'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local ax = tonumber(aim.X)"))


if __name__ == "__main__":
    unittest.main()
