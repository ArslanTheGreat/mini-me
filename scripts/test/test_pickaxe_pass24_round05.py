"""Pass 24 round 5: Pickaxe.gripFrames refuses a non-BasePart Handle and non-finite Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round05Test(unittest.TestCase):
    def test_grip_frames_guards_handle_and_size(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.gripFrames(handle, hand)"):code.index("local function meshTemplate(record)")]
        kind = 'if not handle or not handle:IsA("BasePart") then'
        size = "local size = handle.Size"
        guard = "if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z"
        guard2 = "or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then"
        c1 = "local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)"
        for line in (kind, size, guard, guard2, c1):
            self.assertIn(line, fn)
        self.assertLess(fn.index(kind), fn.index(size))
        self.assertLess(fn.index(size), fn.index(guard))
        self.assertLess(fn.index(guard2), fn.index(c1))
        self.assertEqual(2, fn.count("return CFrame.new(), CFrame.new()"))


if __name__ == "__main__":
    unittest.main()
