"""Pass 50 round 07: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        start = code.index("RunService.PreSimulation:Connect(function(dt)")
        end = code.index("function PickaxeSwing.stop(character)", start)
        fn = code[start:end]
        guard = 'if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or PickaxeClip.LENGTH <= 0 or math.abs(PickaxeClip.LENGTH) == math.huge then'
        body = 'PickaxeClip.LENGTH = 20 / 30'
        read = 'if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
