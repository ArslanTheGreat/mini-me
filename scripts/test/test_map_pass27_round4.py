"""Map audit pass 27 round 4: VaultSurfaces.inVault reads X/Y/Z on a non-Vector3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round4(unittest.TestCase):
    def test_in_vault_type_guard(self) -> None:
        for raw in pair("VaultSurfaces"):
            block = raw[raw.index("local function inVault"):raw.index("local function census")]
            self.assertIn('if typeof(p) ~= "Vector3" then', block)
            self.assertIn("return false", block)
            self.assertIn("return p.X >= IN.x0", block)

if __name__ == "__main__":
    unittest.main()
