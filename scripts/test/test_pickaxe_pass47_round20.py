"""Pass 47 round 20: Seams.closestOnBox refuses a non-CFrame box or non-Vector3 size/point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEAMS = ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only(SEAMS.read_text(encoding="utf-8"))
        fn = code[code.index("function Seams.closestOnBox(box: CFrame, size: Vector3, at: Vector3): Vector3"):code.index("local function seamBox(item)")]
        guard = 'if typeof(box) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(at) ~= "Vector3" then'
        read = "local localPoint = box:PointToObjectSpace(at)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn('return if typeof(at) == "Vector3" then at else Vector3.zero', fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
