"""Map audit pass 27 round 18: RusticForms.start uses a non-Folder HG_RusticLook as its root (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round18(unittest.TestCase):
    def test_forms_start_root_guard(self) -> None:
        for raw in pair("RusticForms"):
            start = raw[raw.index("function Forms.start()"):]
            self.assertIn('if root and not root:IsA("Folder") then', start)
            self.assertIn("root = workspace", start)
            self.assertLess(start.index('if root and not root:IsA("Folder") then'), start.index('print("[Forms] pass 60: shapes")'))

if __name__ == "__main__":
    unittest.main()
