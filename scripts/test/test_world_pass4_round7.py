"""World pass 4 round 7: BETA UndergroundLight.leave must reject non-finite HG_Hour."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UndergroundLight.luau"


class UndergroundLightHourTest(unittest.TestCase):
    def test_beta_leave_checks_finite_hour(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        start = src.index("local function leave(name)")
        block = src[start:start + 500]
        self.assertTrue('if type(hour) == "number" and hour == hour and hour ~= math.huge and hour ~= -math.huge then' in block, "beta leave must reject NaN/inf hour")
        self.assertTrue('if type(hour) == "number" then' not in block, "beta raw hour check remains")

    def test_both_copies_keep_leave_surface_contract(self) -> None:
        for path in (BETA, MAP):
            src = path.read_text(encoding="utf-8")
            self.assertTrue('local hour = workspace:GetAttribute("HG_Hour")' in src, f"{path.name} hour read stays")
            self.assertTrue("Lighting.ClockTime = hour" in src, f"{path.name} clock restore stays")
            self.assertTrue("fadeTo(surface, nil)" in src, f"{path.name} surface fade stays")


if __name__ == "__main__":
    unittest.main()
