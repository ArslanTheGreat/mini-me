"""Pass 43 round 17: PickaxeJuice.on refuses a non-table CONFIG.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeJuice.on(name: string): boolean'):code.index('function PickaxeJuice.linger(name: string, fallback: number): number')]
        lines = [
        'if type(PickaxeJuice.CONFIG) ~= "table" then',
        'if not PickaxeJuice.CONFIG.enabled then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
