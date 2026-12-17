"""Pass 5 round 5: MineLife.hitCreature guards a zero-length shove before Unit."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round05Test(unittest.TestCase):
    def test_shove_guards_zero_before_unit(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local rootedUntil = tonumber(c.model:GetAttribute(\"HG_RootUntil\")) or 0"):code.index("if c.hp <= 0 then")]
        self.assertIn("local away = pivot.Position - c.base.Position", fn)
        self.assertIn("if away.Magnitude < 0.1 then", fn)
        self.assertIn("else", fn)
        self.assertIn("away = away.Unit", fn)
        self.assertNotIn("(pivot.Position - (c.base.Position)).Unit", fn)


if __name__ == "__main__":
    unittest.main()
