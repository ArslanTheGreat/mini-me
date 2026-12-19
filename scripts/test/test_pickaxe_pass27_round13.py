"""Pass 27 round 13: PhysicalMining.ladderTrailColour sanitizes non-finite ladder glow channels."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round13Test(unittest.TestCase):
    def test_ladder_trail_colour_channels_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ladderTrailColour(index: number): Color3"):code.index("local TOOL = {}")]
        guard = "local r, g, b = tonumber(glow and glow[1]), tonumber(glow and glow[2]), tonumber(glow and glow[3])"
        check = 'if type(glow) == "table" and r and g and b and r == r and g == g and b == b and math.abs(r) ~= math.huge and math.abs(g) ~= math.huge and math.abs(b) ~= math.huge then'
        ret = "return Color3.fromRGB(glow[1], glow[2], glow[3])"
        for line in (guard, check, ret):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(check))
        self.assertLess(fn.index(check), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
