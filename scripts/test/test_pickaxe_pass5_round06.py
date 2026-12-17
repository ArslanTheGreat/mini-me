"""Pass 5 round 6: MineLife Swing hits creatures from the end so removals cannot shift indices."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round06Test(unittest.TestCase):
    def test_swing_hits_reverse_order(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local hits = swingReach(player, dir)"):code.index("if took then")]
        self.assertIn("for idx = #hits, 1, -1 do", fn)
        self.assertIn("hitCreature(hits[idx], SWING_DAMAGE, player, \"swing\")", fn)
        self.assertNotIn("for _, i in ipairs(hits) do", fn)


if __name__ == "__main__":
    unittest.main()
