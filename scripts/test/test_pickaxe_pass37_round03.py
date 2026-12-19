"""Pass 37 round 3: OreNodes.folders refuses a non-Instance root.

New in pass 37: OreNodes had no earlier pass; folders called GetChildren on a non-Instance root.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.folders"):code.index("local function validCount")]
        guard = 'if typeof(root) ~= "Instance" then'
        reset = "root = workspace"
        read = "local parent = root or workspace"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
