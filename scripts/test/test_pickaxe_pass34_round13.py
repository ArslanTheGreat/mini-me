"""Pass 34 round 13: PickaxeJuiceClient.onImpact refuses non-number Health before tonumber"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round13Test(unittest.TestCase):
    def test_round_13_on_impact_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        guard = 'if humanoid and type(humanoid.Health) ~= "number" and type(humanoid.Health) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("humanoid = nil", fn)
        read = "local liveHealth = humanoid and tonumber(humanoid.Health)"
        self.assertIn(read, fn)
        self.assertLess(fn.index("local humanoid ="), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
