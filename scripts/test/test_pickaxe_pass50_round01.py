"""Pass 50 round 01: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        start = code.index("PickaxeClip.patternStep")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if type(row.totalFrames) ~= "number" or row.totalFrames ~= row.totalFrames or row.totalFrames <= 0 or math.abs(row.totalFrames) == math.huge then'
        body = 'return "end", 0, fromStage'
        read = 'local totalTime = row.totalFrames / PickaxeClip.FPS'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
