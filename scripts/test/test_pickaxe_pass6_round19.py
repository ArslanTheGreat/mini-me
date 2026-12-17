"""Pass 6 round 19: MiningService uses the same 4-hit default as PhysicalMining."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round19Test(unittest.TestCase):
    def test_mining_service_hits_default_matches(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau").read_text(encoding="utf-8"))
        self.assertIn("local needed = model:GetAttribute('Hits') or 4", code)
        self.assertIn("needed = 4", code)
        self.assertNotIn("local needed = model:GetAttribute('Hits') or 2", code)


if __name__ == "__main__":
    unittest.main()
