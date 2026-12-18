"""Pass 24 round 8: PhysicalMining.nearestSeam refuses a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round08Test(unittest.TestCase):
    def test_nearest_seam_guards_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function nearestSeam"):code.index("local function refuse")]
        no_root = 'if not root then return nil, 0, "no character to swing from", nil end'
        kind = 'if not root:IsA("BasePart") then return nil, 0, "no character to swing from", nil end'
        eye = "local eye = root.Position"
        guard = "if eye.X ~= eye.X or eye.Y ~= eye.Y or eye.Z ~= eye.Z"
        guard2 = "or math.abs(eye.X) == math.huge or math.abs(eye.Y) == math.huge or math.abs(eye.Z) == math.huge then"
        best = "local best, bestScore, bestFace = nil, -1, nil"
        for line in (no_root, kind, eye, guard, guard2, best):
            self.assertIn(line, fn)
        self.assertLess(fn.index(no_root), fn.index(kind))
        self.assertLess(fn.index(kind), fn.index(eye))
        self.assertLess(fn.index(eye), fn.index(guard))
        self.assertLess(fn.index(guard2), fn.index(best))
        self.assertIn('return nil, 0, "character position is not finite", nil', fn[fn.index(guard):fn.index(best)])
        self.assertNotIn("Handle", fn)


if __name__ == "__main__":
    unittest.main()
