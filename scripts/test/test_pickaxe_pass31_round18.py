"""Pass 31 round 18: ToolOwn.wantedIds refuses a non-number BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        start = code.index("local function wantedIds(player)")
        fn = code[start:code.index("local gripped = setmetatable", start)]
        guard = 'if type(rawPick) ~= "number" and type(rawPick) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("rawPick = nil", fn)
        read = "local pick = tonumber(rawPick)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
