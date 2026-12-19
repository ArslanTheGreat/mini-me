"""Pass 43 round 19: Seams.faceOf refuses a non-table entry.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function Seams.faceOf(entry, at: Vector3): Vector3'):code.index('function Seams.models(): { Model }')]
        lines = [
        'if type(entry) ~= "table" then',
        'return if typeof(at) == "Vector3" then at else Vector3.zero',
        # Pass 44 round 10 (source commit 15154081): box and size types are checked before closestOnBox.
        'if typeof(entry.box) == "CFrame" and typeof(entry.size) == "Vector3" then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
