"""Map audit pass 27 round 20: VaultDress.attrNumber calls GetAttribute on a non-Instance model (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round20(unittest.TestCase):
    def test_vault_dress_attr_guard(self) -> None:
        for raw in pair("VaultDress"):
            block = raw[raw.index("local function attrNumber"):raw.index("local function part")]
            self.assertIn('if typeof(model) ~= "Instance" then', block)
            self.assertIn("return fallback", block)
            self.assertLess(block.index('if typeof(model) ~= "Instance" then'), block.index("model:GetAttribute(name)"))

if __name__ == "__main__":
    unittest.main()
