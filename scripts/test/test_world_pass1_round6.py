"""World pass 1 round 6: SprintBar must ignore non-finite stamina attributes."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintBar.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "SprintBar.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class SprintBarFiniteStaminaTest(unittest.TestCase):
    def test_update_rejects_non_finite_values(self) -> None:
        src = read(BETA)
        self.assertIn("local function finiteNumber(value, fallback)", src)
        start = src.index("local function update()")
        end = src.index("RunService.RenderStepped", start)
        block = src[start:end]
        self.assertIn('finiteNumber(tonumber(player:GetAttribute("HG_Stamina")), 1)', block)
        self.assertIn('finiteNumber(tonumber(player:GetAttribute("HG_StaminaSeconds")), value * MAX_SECONDS)', block)
        self.assertIn("value = math.clamp(value, 0, 1)", block)
        self.assertIn("seconds = math.clamp(seconds, 0, MAX_SECONDS)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
