"""World pass 1 round 7: UltimateBar must reject non-finite charge, ready time and payload seconds."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateBar.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class UltimateBarFiniteNumbersTest(unittest.TestCase):
    def test_attributes_and_payload_are_finite(self) -> None:
        src = read(BETA)
        self.assertIn("local function finiteNumber(value, fallback)", src)
        start = src.index("local function draw()")
        end = src.index("local function fire()", start)
        block = src[start:end]
        self.assertIn('finiteNumber(tonumber(player:GetAttribute("HG_UltCharge")), 0)', block)
        self.assertIn('finiteNumber(tonumber(player:GetAttribute("HG_UltReadyAt")), 0)', block)
        self.assertNotIn('tonumber(player:GetAttribute("HG_UltCharge")) or 0', block)
        # World pass 12 round 3 (85030c26) guards payload.seconds type before tonumber.
        self.assertIn("local rawSeconds = payload.seconds", src)
        self.assertIn('if type(rawSeconds) ~= "number" and type(rawSeconds) ~= "string" then', src)
        self.assertIn("seconds = finiteNumber(tonumber(rawSeconds), Ultimate.CINEMATIC)", src)
        self.assertNotIn("seconds = tonumber(payload.seconds) or Ultimate.CINEMATIC", src)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
