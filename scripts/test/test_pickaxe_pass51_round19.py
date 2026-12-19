"""Pass 51 round 19: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        start = code.index("function ToolUse.start()")
        end = code.index("return ToolUse")
        fn = code[start:end]
        pinned = 'local idList = if type(Tools.IDS) == "table" then Tools.IDS else {}'
        guard = 'if type(id) == "string" then'
        insert = "table.insert(cleanIds, id)"
        reset = "idList = cleanIds"
        concat = 'table.concat(idList, ", ")'
        for s in (pinned, guard, insert, reset, concat):
            self.assertIn(s, fn)
        self.assertLess(fn.index(pinned), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(insert))
        self.assertLess(fn.index(insert), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(concat))


if __name__ == "__main__":
    unittest.main()
