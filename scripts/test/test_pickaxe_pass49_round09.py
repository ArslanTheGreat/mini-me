"""Pass 49 round 09: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function poolIntact(): boolean"):code.index("local function poolCount(value, fallback, cap): number", code.index("local function poolIntact(): boolean"))]
        guard = 'if type(hitPool) ~= "table" or type(hitPool.flash) ~= "table" or type(hitPool.chips) ~= "table" or type(hitPool.numbers) ~= "table" or type(hitPool.slash) ~= "table" or type(hitPool.sparks) ~= "table" then'
        read = 'if not hitPool or not hitPool.flash or not hitPool.flash.part or not hitPool.flash.part.Parent then'
        self.assertIn(guard, fn)
        self.assertIn('return false', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
