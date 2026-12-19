"""Map audit pass 26 round 14: TreeDepth.start writes OnInvoke on a wrong-class TreeControl (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round14(unittest.TestCase):
    def test_tree_control_class_guard(self) -> None:
        for raw in pair("TreeDepth"):
            start = raw[raw.index("function TreeDepth.start()"):]
            self.assertIn('if control and not control:IsA("BindableFunction") then', start)
            self.assertIn("control:Destroy()", start)
            self.assertIn("control = nil", start)
            self.assertLess(start.index("control = nil"), start.index("if not control then"))

if __name__ == "__main__":
    unittest.main()
