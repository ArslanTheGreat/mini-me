"""Pass 51 round 18: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        start = code.index("local function setFor(player, name, seconds)")
        end = code.index("local JOBS = {")
        fn = code[start:end]
        previous = "local previous = byName[name]"
        guard = 'if type(previous) ~= "number" or previous ~= previous or math.abs(previous) == math.huge then'
        reset = "previous = 0"
        read = "local token = previous + 1"
        for s in (previous, guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(previous), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])
        self.assertNotIn("local token = (byName[name] or 0) + 1", fn)


if __name__ == "__main__":
    unittest.main()
