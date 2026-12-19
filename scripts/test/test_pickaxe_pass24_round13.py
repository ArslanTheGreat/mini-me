"""Pass 24 round 13: PhysicalMining.looseCore refuses a non-finite root CFrame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round13Test(unittest.TestCase):
    def test_loose_core_guards_root_cframe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        start = code.index("function PhysicalMining.looseCore")
        fn = code[start:code.index("local at = (root :: BasePart).CFrame * CFrame.new(0, -2.4, -5)", start) + 70]
        kind = 'if not root:IsA("BasePart") then'
        cframe = "local rootCFrame = (root :: BasePart).CFrame"
        pos = "local rootPos = rootCFrame.Position"
        guard = "if rootPos.X ~= rootPos.X or rootPos.Y ~= rootPos.Y or rootPos.Z ~= rootPos.Z"
        guard2 = "or math.abs(rootPos.X) == math.huge or math.abs(rootPos.Y) == math.huge or math.abs(rootPos.Z) == math.huge then"
        at = "local at = (root :: BasePart).CFrame * CFrame.new(0, -2.4, -5)"
        for line in (kind, cframe, pos, guard, guard2, at):
            self.assertIn(line, fn)
        self.assertLess(fn.index(kind), fn.index(cframe))
        self.assertLess(fn.index(cframe), fn.index(pos))
        self.assertLess(fn.index(pos), fn.index(guard))
        self.assertLess(fn.index(guard2), fn.index(at))
        self.assertIn('return false, "root position is not finite"', fn[fn.index(guard):fn.index(at)])


if __name__ == "__main__":
    unittest.main()
