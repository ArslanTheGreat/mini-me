"""Pass 50 round 06: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        start = code.index("RunService.PreSimulation:Connect(function(dt)")
        end = code.index("function PickaxeSwing.stop(character)", start)
        fn = code[start:end]
        guard = 'if type(PickaxeClip.FPS) ~= "number" or PickaxeClip.FPS ~= PickaxeClip.FPS or PickaxeClip.FPS <= 0 or math.abs(PickaxeClip.FPS) == math.huge then'
        body = 'PickaxeClip.FPS = 30'
        read = 'and state.elapsed - contactAt > 1 / PickaxeClip.FPS then'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
