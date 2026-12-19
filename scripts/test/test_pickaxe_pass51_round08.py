"""Pass 51 round 08: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        start = code.index("local function pick(weights: { number }, roll: number): number")
        end = code.index("local function safeRoll(roll: number): number")
        fn = code[start:end]
        guard = 'if type(w) == "number" and w == w and math.abs(w) ~= math.huge then'
        total = "total += w"
        running_start = "local running = 0"
        running = "running += w"
        for s in (guard, total, running_start, running):
            self.assertIn(s, fn)
        first = fn.index(guard)
        self.assertLess(first, fn.index(total))
        second = fn.index(guard, fn.index(running_start))
        self.assertLess(second, fn.index(running))


if __name__ == "__main__":
    unittest.main()
