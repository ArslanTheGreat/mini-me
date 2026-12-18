"""Map audit pass 27 round 16: RusticForms.occupied reads Position on a non-BasePart tree trunk (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round16(unittest.TestCase):
    def test_forms_occupied_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("local function occupied()"):raw.index("-- hide a part")]
            self.assertIn('if trunk and trunk:IsA("BasePart") then', block)
            self.assertNotIn("if trunk then\n\t\t\t\ttable.insert(spots, trunk.Position)", block)

if __name__ == "__main__":
    unittest.main()
