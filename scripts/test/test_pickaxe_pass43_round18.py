"""Pass 43 round 18: Seams.nearest refuses a non-Vector3 point and a bad maxDistance.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function Seams.nearest(at: Vector3, maxDistance: number?)'):code.index('function Seams.pointOf(model: Model): Vector3?')]
        lines = [
        'if typeof(at) ~= "Vector3" then',
        'return nil, math.huge, "", nil',
        'if maxDistance ~= nil then',
        'if type(maxDistance) ~= "number" or maxDistance ~= maxDistance or maxDistance <= 0 or math.abs(maxDistance) == math.huge then',
        'maxDistance = nil',
        'local best, bestDistance, bestTier, bestFace',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
