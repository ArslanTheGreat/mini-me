"""Pass 46 round 1: MineLifeClient.healthColor refuses a non-number or NaN health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function healthColor(h: number): Color3"):code.index("local lastShown = 100")]
        guard = 'if type(h) ~= "number" or h ~= h then'
        read = "if h > 60 then"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("h = 0", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
