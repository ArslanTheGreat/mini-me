"""Map audit pass 28 round 17: VaultDress.seeded multiplies non-number or non-finite x/z (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round17(unittest.TestCase):
    def test_vault_dress_seeded_guard(self) -> None:
        for raw in pair("VaultDress"):
            block = raw[raw.index("local function seeded(x, z)"):raw.index("function Vault.start()")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number"', block)
            self.assertIn("x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then", block)
            self.assertIn("return 0", block)
            self.assertLess(block.index("return 0"), block.index("x * 3.7 + z * 5.1"))


if __name__ == "__main__":
    unittest.main()
