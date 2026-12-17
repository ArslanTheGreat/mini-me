"""Pass 5 round 2: ToolOwn.handBack does not equip a dead respawn body."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round02Test(unittest.TestCase):
    def test_handback_refuses_dead_humanoid(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function handBack(player, char)"):code.index("local function hook(player)")]
        self.assertIn('if type(hum.Health) == "number" and hum.Health <= 0 then', fn)
        self.assertIn("return", fn)
        self.assertLess(fn.index('if type(hum.Health) == "number" and hum.Health <= 0 then'), fn.index("ToolOwn.sync(player)"))


if __name__ == "__main__":
    unittest.main()
