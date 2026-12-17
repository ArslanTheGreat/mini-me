"""Pass 9 round 17: MiningService.takeCores sanitizes a NaN or fractional count."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round17Test(unittest.TestCase):
    def test_take_cores_sanitizes_count(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.takeCores(player, n)"):code.index("local state = {}")]
        self.assertIn("local raw = tonumber(n) or 1", fn)
        self.assertIn("if not (raw >= 1) then", fn)
        self.assertIn("raw = 1", fn)
        self.assertIn("local want = math.max(1, math.floor(raw))", fn)
        self.assertNotIn("math.floor(n or 1)", fn)


if __name__ == "__main__":
    unittest.main()
