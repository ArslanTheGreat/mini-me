"""Map audit pass 26 round 18: VaultFix.start resizes any child named Shaft of light (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round18(unittest.TestCase):
    def test_vault_fix_shaft_basepart(self) -> None:
        for raw in pair("VaultFix"):
            block = raw[raw.index("-- the shaft of light"):raw.index("return Vault")]
            self.assertIn('if shaft and shaft:IsA("BasePart") then', block)
            self.assertNotIn("if shaft then", block)

if __name__ == "__main__":
    unittest.main()
