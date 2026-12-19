"""Pass 51 round 12: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        start = code.index("function Seams.closestOnBox(box: CFrame, size: Vector3, at: Vector3): Vector3")
        end = code.index("local function seamBox(item)")
        fn = code[start:end]
        at_guard = "if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z"
        size_guard = "if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z"
        read = "local localPoint = box:PointToObjectSpace(at)"
        for s in (at_guard, size_guard, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(at_guard), fn.index(size_guard))
        self.assertLess(fn.index(size_guard), fn.index(read))
        block = fn[fn.index(size_guard):fn.index(read)]
        self.assertIn("return Vector3.zero", block)
        self.assertIn("math.abs(size.Z) == math.huge", block)


if __name__ == "__main__":
    unittest.main()
