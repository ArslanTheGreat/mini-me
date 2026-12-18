"""Pass 45 round 1: PickaxeJuice.linger refuses a non-table CONFIG.

New in pass 45: pass 43 round 17 guarded a non-table CONFIG in on(); linger still
indexed PickaxeJuice.CONFIG[name] on a non-table CONFIG.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.linger(name: string, fallback: number): number"):code.index("local function sparkCount()")]
        name_guard = 'if type(name) ~= "string" then'
        table_guard = 'if type(PickaxeJuice.CONFIG) ~= "table" then'
        read = "local raw = PickaxeJuice.CONFIG[name]"
        self.assertIn(name_guard, fn)
        self.assertIn(table_guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(name_guard), fn.index(table_guard))
        self.assertLess(fn.index(table_guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
