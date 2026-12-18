"""Pass 49 round 03: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)", code.index("function PickaxeClip.patternTap(state)"))]
        guard = 'if type(PickaxeClip.STRIKES) ~= "table" or #PickaxeClip.STRIKES < 1 then'
        read = 'local stage = math.clamp(math.floor(raw), 1, #PickaxeClip.STRIKES)'
        self.assertIn(guard, fn)
        self.assertIn('return "ignore", 0', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
