"""Pass 32 round 06: PickaxeJuiceClient.poolCount refuses a non-number pool size before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function poolCount(value, fallback, cap): number"):code.index("local function ensurePool()")]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("value = nil", fn)
        read = "local n = tonumber(value) or fallback"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
