"""Pass 6 round 12: MineLife.hitCreature sanitizes a NaN root timer."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round12Test(unittest.TestCase):
    def test_hit_creature_sanitizes_root_timer(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local rootedUntil = tonumber(c.model:GetAttribute("HG_RootUntil")) or 0'):code.index("if os.clock() >= rootedUntil then")]
        self.assertIn('if type(rootedUntil) ~= "number" or not (rootedUntil >= 0) then', fn)
        self.assertIn("rootedUntil = 0", fn)


if __name__ == "__main__":
    unittest.main()
