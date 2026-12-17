"""World pass 2 round 10: VillageReveal coreCount must reject non-finite BETA_Cores."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VillageCoreCountGuardTest(unittest.TestCase):
    def test_core_count_is_finite_integer(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function coreCount(): number")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn('local value = player:GetAttribute("BETA_Cores")', block, path)
            self.assertIn("type(value) ~= \"number\" or value ~= value or value == math.huge or value == -math.huge", block, path)
            self.assertIn("return 0", block, path)
            self.assertIn("return math.max(0, math.floor(value))", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
