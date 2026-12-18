"""Pass 9 round 12: PickaxeJuiceClient.onImpact ignores a NaN health body."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round12Test(unittest.TestCase):
    def test_juice_impact_rejects_nan_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        impact = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        old = "if not character or player.Character ~= character or not humanoid or not liveHealth or liveHealth ~= liveHealth or liveHealth <= 0 or math.abs(liveHealth) == math.huge then"
        new = 'if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then'
        self.assertIn(old, impact)
        self.assertIn(new, impact)
        self.assertLess(impact.index(old), impact.index(new))
        self.assertLess(impact.index(new), impact.index("if not state.tool then"))


if __name__ == "__main__":
    unittest.main()
