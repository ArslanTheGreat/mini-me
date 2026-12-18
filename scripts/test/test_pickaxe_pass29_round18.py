"""Pass 29 round 18: MiningService.takeCores refuses a non-number, non-string count."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.takeCores(player, n)"):code.index("local state = {}")]
        guard = 'if type(n) ~= "number" and type(n) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local raw = tonumber(n) or 1"))
        self.assertIn("n = 1", fn[fn.index(guard):fn.index("local raw = tonumber(n) or 1")])


if __name__ == "__main__":
    unittest.main()
