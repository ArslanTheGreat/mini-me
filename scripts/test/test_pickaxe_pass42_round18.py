"""Pass 42 round 18: ToolUse.setFor refuses a non-Instance player"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function setFor(player, name, seconds)'):code.index('local JOBS = {')]
        guards = ['if typeof(player) ~= "Instance" then', 'return', 'local byName = useTokens[player]']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('if typeof(player) ~= "Instance" then', 'return'), ('return', 'local byName = useTokens[player]')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
