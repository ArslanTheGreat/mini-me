"""Pass 9 round 14: a break echo after more than 0.05 s of lag does not replay the full hit juice."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round14Test(unittest.TestCase):
    def test_break_echo_dedupe_under_lag(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        impact = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        self.assertIn("local lastImpactBreaking = nil", code)
        self.assertIn("local breakEcho = breaking == true and lastImpactBreaking == false", impact)
        self.assertIn("lastImpactBreaking = breaking == true", impact)
        self.assertIn("if breakEcho then", impact)
        self.assertIn("duplicate = true", impact)
        self.assertIn("if duplicate then", impact)
        self.assertLess(impact.index("if breakEcho then"), impact.index("if duplicate then"))
        self.assertLess(impact.index("lastImpactBreaking = breaking == true"), impact.index("if duplicate then"))
        self.assertLess(impact.index("if duplicate then"), impact.index("flash(at, colour)"))


if __name__ == "__main__":
    unittest.main()
