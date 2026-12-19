"""Pass 24 round 7: MineLifeClient.seamAhead refuses a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round07Test(unittest.TestCase):
    def test_seam_ahead_guards_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function seamAhead(aim: Vector3)"):code.index("local function startStrike(stage: number)")]
        root = "local root = ch and ch:FindFirstChild(\"HumanoidRootPart\")"
        kind = 'if not root:IsA("BasePart") then'
        pos = "local rootPos = (root :: BasePart).Position"
        guard = "if rootPos.X ~= rootPos.X or rootPos.Y ~= rootPos.Y or rootPos.Z ~= rootPos.Z"
        guard2 = "or math.abs(rootPos.X) == math.huge or math.abs(rootPos.Y) == math.huge or math.abs(rootPos.Z) == math.huge then"
        best = "local best, bestD, bestFacing = nil, math.huge, -1"
        delta = "local delta = entry.point - rootPos"
        for line in (root, kind, pos, guard, guard2, best, delta):
            self.assertIn(line, fn)
        self.assertLess(fn.index(root), fn.index(kind))
        self.assertLess(fn.index(kind), fn.index(pos))
        self.assertLess(fn.index(pos), fn.index(guard))
        self.assertLess(fn.index(guard2), fn.index(best))
        self.assertIn("return \"none\"", fn[fn.index(kind):fn.index(pos)])
        self.assertIn("return \"none\"", fn[fn.index(guard):fn.index(best)])
        self.assertNotIn("entry.point - root.Position", fn)


if __name__ == "__main__":
    unittest.main()
