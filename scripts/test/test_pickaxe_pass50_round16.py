"""Pass 50 round 16: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        start = code.index("function Seams.closestOnBox")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z'
        body = 'return Vector3.zero'
        read = 'local localPoint = box:PointToObjectSpace(at)'
        for s in (guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(body, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
