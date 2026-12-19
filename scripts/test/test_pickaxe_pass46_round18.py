"""Pass 46 round 18: ToolUse.setFor refuses a bad attribute name or delay."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function setFor(player, name, seconds)"):code.index("local JOBS = {")]
        name_guard = 'if type(name) ~= "string" or name == "" then'
        delay_guard = 'if type(seconds) ~= "number" or seconds ~= seconds or math.abs(seconds) == math.huge or seconds < 0 then'
        write = "player:SetAttribute(name, true)"
        delay = "task.delay(seconds, function()"
        self.assertIn(name_guard, fn)
        self.assertIn(delay_guard, fn)
        self.assertIn("seconds = 0", fn)
        self.assertLess(fn.index(name_guard), fn.index(write))
        self.assertLess(fn.index(delay_guard), fn.index(delay))
        self.assertLess(fn.index(delay_guard), fn.index("seconds = 0"))
        self.assertLess(fn.index("seconds = 0"), fn.index(delay))
        self.assertIn("return", fn[fn.index(name_guard):fn.index(write)])


if __name__ == "__main__":
    unittest.main()
