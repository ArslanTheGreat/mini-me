"""Pass 39 round 5: MineLife.swingGap refuses a non-number gap table entry.

New in pass 39: the gap list is checked as a table but each fallback entry was still passed raw to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        rest = code[code.index("local function swingGap"):]
        fn = rest[:rest.find("\nlocal function ", 10)]
        index = "local pickIndex = math.clamp(math.floor(pick), 1, #gaps)"
        raw = "local rawGap = gaps[pickIndex]"
        guard = 'if type(rawGap) ~= "number" and type(rawGap) ~= "string" then'
        read = "local fallback = tonumber(rawGap)"
        for line in (index, raw, guard, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(index), fn.index(raw))
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertNotIn("tonumber(gaps[pickIndex])", fn)


if __name__ == "__main__":
    unittest.main()
