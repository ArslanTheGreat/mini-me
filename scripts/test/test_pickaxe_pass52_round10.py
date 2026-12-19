"""Pass 52 round 10: PickaxeJuiceClient.poolIntact refuses non-table chip, number and spark slots."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function poolIntact()"):code.index("local function ensurePool()")]
        guard = 'if type(slot) ~= "table" then'
        self.assertGreaterEqual(fn.count(guard), 3)
        checks = "if not slot.part or not slot.part.Parent then"
        self.assertGreaterEqual(fn.count(checks), 3)
        pos = 0
        for _ in range(3):
            g = fn.index(guard, pos)
            c = fn.index(checks, g)
            self.assertLess(g, c)
            pos = c + len(checks)


if __name__ == "__main__":
    unittest.main()
