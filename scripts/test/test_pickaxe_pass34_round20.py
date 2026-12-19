"""Pass 34 round 20: PickaxeJuiceClient.onImpact refuses a non-Instance state character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round20Test(unittest.TestCase):
    def test_round_20_on_impact_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn("character = nil", fn)
        self.assertLess(fn.index("local character = state.character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('character and character:FindFirstChildOfClass("Humanoid")'))


if __name__ == "__main__":
    unittest.main()
