"""Pass 49 round 10: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickNow(): number"):code.index("local function profileNow()", code.index("local function pickNow(): number"))]
        guard = 'if type(Juice.ORDER) ~= "table" then'
        read = 'for index, rowKey in ipairs(Juice.ORDER) do'
        self.assertIn(guard, fn)
        self.assertIn('Juice.ORDER = {}', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index('if character then'), fn.index(read))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
