"""World pass 4 round 3: DeepWellClient viewport reads must reject non-finite values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


class DeepWellClientViewportTest(unittest.TestCase):
    def test_both_copies_guard_viewport_width(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("return finiteNumber(camera and camera.ViewportSize.X, 320)" in src, f"{label} viewportW must use finiteNumber")
            self.assertTrue("camera and camera.ViewportSize.X or 320" not in src, f"{label} raw viewportW remains")

    def test_beta_guards_viewport_height(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertTrue("return finiteNumber(camera and camera.ViewportSize.Y, 720)" in src, "beta viewportH must use finiteNumber")
        self.assertTrue("camera and camera.ViewportSize.Y or 720" not in src, "beta raw viewportH remains")
        self.assertTrue("local function viewportH" in MAP.read_text(encoding="utf-8"), "map now shares viewportH")
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
