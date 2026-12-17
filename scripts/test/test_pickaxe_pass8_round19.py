"""Pass 8 round 19: WorldMotion reads Hits and Spent for seam shard glow."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass8Round19Test(unittest.TestCase):
    def test_world_motion_uses_hits_and_spent(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau").read_text(encoding="utf-8"))
        block = code[code.index("if #seams > 0 then"):code.index("if #crystals > 0 then")]
        self.assertIn("local need = tonumber(entry.m:GetAttribute(\"Hits\")) or tonumber(entry.m:GetAttribute(\"MineNeed\")) or 4", block)
        self.assertIn("local hits = tonumber(entry.m:GetAttribute(\"MineStr\")) or 0", block)
        self.assertIn("local intact = not entry.m:GetAttribute(\"Spent\") and hits < need", block)
        self.assertNotIn("(entry.m:GetAttribute(\"MineStr\") or 0) < (entry.m:GetAttribute(\"MineNeed\") or 4)", block)


if __name__ == "__main__":
    unittest.main()
