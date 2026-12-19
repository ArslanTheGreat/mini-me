"""Pass 32 round 19: PhysicalMining.ladderTrailColour refuses non-number glow channels before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ladderTrailColour(index: number): Color3"):code.index("local TOOL = {}")]
        self.assertIn('if type(glow) ~= "table" then', fn)
        self.assertIn("glow = nil", fn)
        self.assertIn("local function glowChannel(value)", fn)
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn)
        read = "local r, g, b = tonumber(glow and glow[1]), tonumber(glow and glow[2]), tonumber(glow and glow[3])"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
