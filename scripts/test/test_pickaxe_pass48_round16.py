"""Pass 48 round 16: PickaxeJuiceClient.floatNumber refuses an empty number pool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)"):code.index("local function bannerWidth(): number")]
        guard = 'if not made or type(made.numbers) ~= "table" or #made.numbers == 0 then'
        read = "made.nextNumber = made.nextNumber % #made.numbers + 1"
        self.assertIn(guard, fn)
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
