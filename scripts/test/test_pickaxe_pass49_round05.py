"""Pass 49 round 05: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.index("return PickaxeClip", code.index("function PickaxeClip.patternStep(state, dt: number)"))]
        guard = 'if type(PickaxeClip.FPS) ~= "number" or PickaxeClip.FPS ~= PickaxeClip.FPS or PickaxeClip.FPS <= 0 or math.abs(PickaxeClip.FPS) == math.huge then'
        read = 'local totalTime = row.totalFrames / PickaxeClip.FPS'
        self.assertIn(guard, fn)
        self.assertIn('PickaxeClip.FPS = 30', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
