"""Pass 48 round 20: ToolOwn.pickaxeCurrent refuses a non-table record."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeCurrent(player, id, tool)"):code.index("local function wantedIds(player)")]
        guard = 'if type(record) ~= "table" then'
        read = "local wanted = record and record.template"
        self.assertIn(guard, fn)
        self.assertIn("record = nil", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index("local record = pickaxeRecord(tier)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
