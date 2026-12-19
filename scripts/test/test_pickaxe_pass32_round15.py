"""Pass 32 round 15: PickaxeCarry.step refuses a non-number stage attribute before stageShown tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step(dt)"):code.index("local bound = false")]
        guard = 'if type(rawStage) ~= "number" and type(rawStage) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("rawStage = 1", fn)
        read = "local stageShown = tonumber(rawStage) or 1"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
