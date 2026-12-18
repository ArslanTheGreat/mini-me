"""Pass 51 round 17: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        start = code.index("local function studs(size: Vector3): string")
        end = code.index("local fitDone = setmetatable")
        fn = code[start:end]
        guard = 'if typeof(size) ~= "Vector3" then'
        reset = 'return "0.00 x 0.00 x 0.00"'
        read = 'return string.format("%.2f x %.2f x %.2f", size.X, size.Y, size.Z)'
        for s in (guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
