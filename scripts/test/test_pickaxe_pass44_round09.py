"""Pass 44 round 9: Seams.folders skips a non-table or non-Instance entry.

New in pass 44: folders read entry.model.Parent with no type guard on the entry or
model.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Seams.folders(): { Instance }"):code.index("function Seams.nearest")]
        loop = "for _, entry in ipairs(Seams.all()) do"
        guard = 'if type(entry) == "table" and typeof(entry.model) == "Instance" then'
        parent = "local parent = entry.model.Parent"
        self.assertIn(loop, fn)
        self.assertIn(guard, fn)
        self.assertIn(parent, fn)
        self.assertLess(fn.index(loop), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(parent))


if __name__ == "__main__":
    unittest.main()
