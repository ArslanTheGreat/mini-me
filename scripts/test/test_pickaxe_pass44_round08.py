"""Pass 44 round 8: Seams.models skips a non-table or non-Instance entry.

New in pass 44: pass 43 round 19 guarded faceOf entry type; models still read
entry.model with no type guard and could insert a non-Instance model.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Seams.models(): { Model }"):code.index("function Seams.folders()")]
        loop = "for _, entry in ipairs(Seams.all()) do"
        guard = 'if type(entry) == "table" and typeof(entry.model) == "Instance" then'
        self.assertIn(loop, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(loop), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
