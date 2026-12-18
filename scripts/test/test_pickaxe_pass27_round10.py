"""Pass 27 round 10: PickaxeJuiceClient.criticalColour rejects a Color3 with non-finite channels."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round10Test(unittest.TestCase):
    def test_critical_colour_channels_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function criticalColour(): Color3"):code.index("local function floatNumber(")]
        kind = 'if typeof(CONFIG.criticalColour) == "Color3" then'
        local = "local c = CONFIG.criticalColour"
        guard = "if c.R == c.R and c.G == c.G and c.B == c.B"
        guard2 = "and math.abs(c.R) ~= math.huge and math.abs(c.G) ~= math.huge and math.abs(c.B) ~= math.huge then"
        fallback = "return Color3.fromRGB(255, 214, 120)"
        for line in (kind, local, guard, guard2, fallback):
            self.assertIn(line, fn)
        self.assertLess(fn.index(kind), fn.index(local))
        self.assertLess(fn.index(local), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(guard2))
        self.assertLess(fn.index(guard2), fn.index(fallback, fn.index(guard2)))


if __name__ == "__main__":
    unittest.main()
