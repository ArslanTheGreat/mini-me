"""Map audit pass 27 round 17: RusticForms.folder reuses a wrong-class folder and raw parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round17(unittest.TestCase):
    def test_forms_folder_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("local function folder(name, parent)"):raw.index("local function part")]
            self.assertIn('local base = if typeof(parent) == "Instance" then parent else root', block)
            self.assertIn("if typeof(base) ~= \"Instance\" then", block)
            self.assertIn('if f and not f:IsA("Folder") then', block)
            self.assertIn("f:Destroy()", block)
            self.assertIn("f = nil", block)

if __name__ == "__main__":
    unittest.main()
