"""Pass 25 round 2: PickaxeJuice.on refuses a non-string name."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeJuice.on(name: string): boolean'):code.index('function PickaxeJuice.linger(name: string, fallback: number): number')]
        lines = [
        'if type(name) ~= "string" then',
        'return false',
        'if not PickaxeJuice.CONFIG.enabled then',
        'return PickaxeJuice.CONFIG[name] == true',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
