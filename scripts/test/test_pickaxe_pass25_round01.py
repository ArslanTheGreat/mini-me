"""Pass 25 round 1: PickaxeJuice.linger refuses a non-string name."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round01Test(unittest.TestCase):
    def test_linger_requires_a_string_name(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.linger(name: string, fallback: number): number"):code.index("local function sparkCount()")]
        guard = 'if type(name) ~= "string" then'
        ret = "return fallback"
        read = "local value = tonumber(PickaxeJuice.CONFIG[name])"
        for line in (guard, ret, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(ret, fn[fn.index(guard):fn.index(read)])
        self.assertNotIn("PickaxeJuice.CONFIG[name]", fn[:fn.index(guard)].replace('if type(name) ~= "string" then', ""))


if __name__ == "__main__":
    unittest.main()
