"""Pass 11 round 17: ToolUse sack sanitizes Haul count."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round17Test(unittest.TestCase):
    def test_sack_sanitizes_haul_count(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        self.assertIn('local raw = tonumber(player:GetAttribute("Haul")) or 0', code)
        self.assertIn("if raw ~= raw or raw == math.huge or raw == -math.huge or raw < 0 then", code)
        self.assertIn("local haul = math.floor(raw) + 1", code)
        self.assertIn('player:SetAttribute("Haul", haul)', code)
        self.assertNotIn('(tonumber(player:GetAttribute("Haul")) or 0) + 1', code)


if __name__ == "__main__":
    unittest.main()
