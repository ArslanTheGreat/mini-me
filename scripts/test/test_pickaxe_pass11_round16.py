"""Pass 11 round 16: PickaxeJuiceClient.onImpact rejects infinite LastHitPoints."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round16Test(unittest.TestCase):
    def test_impact_rejects_infinite_last_hit_points(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        self.assertIn("if dealt == math.huge or dealt == -math.huge or dealt ~= dealt then", fn)
        self.assertIn("dealt = nil", fn)
        self.assertLess(fn.index('local dealt = seam and seam:GetAttribute("LastHitPoints")'), fn.index("if dealt == math.huge or dealt == -math.huge or dealt ~= dealt then"))
        self.assertLess(fn.index("if dealt == math.huge or dealt == -math.huge or dealt ~= dealt then"), fn.index("if type(dealt) == \"number\" and dealt > 0 then"))


if __name__ == "__main__":
    unittest.main()
