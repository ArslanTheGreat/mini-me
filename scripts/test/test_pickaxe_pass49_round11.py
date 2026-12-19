"""Pass 49 round 11: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function criticalColour(): Color3"):code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)", code.index("local function criticalColour(): Color3"))]
        guard = 'if type(CONFIG) ~= "table" then'
        read = 'if typeof(CONFIG.criticalColour) == "Color3" then'
        self.assertIn(guard, fn)
        self.assertIn('return Color3.fromRGB(255, 214, 120)', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
