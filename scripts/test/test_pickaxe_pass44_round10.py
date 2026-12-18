"""Pass 44 round 10: Seams.faceOf refuses bad box, size and point types.

New in pass 44: pass 43 round 19 guarded a non-table entry; faceOf still passed any
truthy box and size to closestOnBox and returned any point value.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Seams.faceOf(entry, at: Vector3): Vector3"):code.index("function Seams.models()")]
        box = 'if typeof(entry.box) == "CFrame" and typeof(entry.size) == "Vector3" then'
        call = "return Seams.closestOnBox(entry.box, entry.size, at)"
        point = 'if typeof(entry.point) == "Vector3" then'
        self.assertIn(box, fn)
        self.assertIn(call, fn)
        self.assertIn(point, fn)
        self.assertLess(fn.index(box), fn.index(call))
        self.assertLess(fn.index(call), fn.index(point))


if __name__ == "__main__":
    unittest.main()
