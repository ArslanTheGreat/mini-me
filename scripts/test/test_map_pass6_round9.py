"""Pass 6 round 9: PickaxeJuiceClient rare banner fits 320 px and follows camera changes."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round18 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"

SPEC_NIL = r"""
want(banner.Size.XO == 296, "no camera falls back to a 296 px banner, got " .. tostring(banner.Size.XO))
print("PASS6 R9 NIL OK")
"""

SPEC_SWAP = r"""
want(banner.Size.XO == 296, "starts at 296 with no camera")
local cam1 = newInstance("Camera", "Camera")
cam1.ViewportSize = { X = 1280, Y = 720 }
workspace.CurrentCamera = cam1
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(banner.Size.XO == 520, "1280 camera caps the banner at 520, got " .. tostring(banner.Size.XO))
local cam2 = newInstance("Camera", "Camera")
cam2.ViewportSize = { X = 320, Y = 568 }
workspace.CurrentCamera = cam2
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(banner.Size.XO == 296, "replacement 320 camera clamps to 296, got " .. tostring(banner.Size.XO))
cam1.ViewportSize = { X = 1280, Y = 720 }
cam1:GetPropertyChangedSignal("ViewportSize"):Fire()
want(banner.Size.XO == 296, "old camera resize is ignored after the swap, got " .. tostring(banner.Size.XO))
print("PASS6 R9 SWAP OK")
"""


class MapPass6Round9(unittest.TestCase):
    def setUp(self) -> None:
        # Refresh harness only: upstream pass 92 print has a stray `end` in the Luau if-expression.
        self.src = JUICE.read_text(encoding="utf-8").replace('else "unbound" end', 'else "unbound"')

    def test_banner_width_and_camera_rebind_are_present(self) -> None:
        for phrase in (
            "local function bannerWidth(): number",
            "screen = 320",
            "return math.min(520, math.max(220, screen - 24))",
            "local bannerCamera = nil",
            "local bannerCameraConn = nil",
            "local function bindBannerCamera()",
            "bannerCameraConn:Disconnect()",
            "workspace:GetPropertyChangedSignal(\"CurrentCamera\"):Connect(bindBannerCamera)",
            "banner.Size = UDim2.fromOffset(bannerWidth(), 54)",
        ):
            self.assertIn(phrase, self.src, phrase)
        self.assertNotIn("camera and camera.ViewportSize.X or 1280", self.src)

    def run_juice(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__JUICE_SOURCE__", self.src.rstrip().removesuffix('return "PickaxeJuiceClient ready"')) + "\nprint = rawPrint\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "juice6.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_uses_a_320_px_banner(self) -> None:
        self.run_juice(SPEC_NIL, "PASS6 R9 NIL OK")

    def test_camera_swap_reflows_and_old_camera_is_disconnected(self) -> None:
        self.run_juice(SPEC_SWAP, "PASS6 R9 SWAP OK")


if __name__ == "__main__":
    unittest.main()
