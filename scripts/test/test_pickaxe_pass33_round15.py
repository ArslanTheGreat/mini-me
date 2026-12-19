"""Pass 33 round 15: ToolOwn.equipped refuses a non-string tool id before toolName concatenation.

New in pass 33: pass 26 round 20 guarded a non-Instance player; a nil, table or number id still errored in toolName."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.equipped(player, id)"):code.index("local equipBusy")]
        guard = 'if type(id) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("toolName(id, player)"))


if __name__ == "__main__":
    unittest.main()
