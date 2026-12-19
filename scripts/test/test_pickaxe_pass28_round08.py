"""Pass 28 round 8: PickaxeLadder.row refuses a non-number, non-string index."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.row(index: number)"):code.index("function PickaxeLadder.byKey(key: string)")]
        guard = 'if type(index) ~= "number" and type(index) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(index)"))
        block = fn[fn.index(guard):fn.index("local n = tonumber(index)")]
        self.assertIn("index = 1", block)


if __name__ == "__main__":
    unittest.main()
