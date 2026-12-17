"""Pass 8 round 5: UltimateCinema binds the live camera inside finish before restoring it."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CINEMA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"

SPEC_LATE_SWAP = r"""
local cameraB = newInstance("Part", "CameraB")
cameraB.CameraType = Enum.CameraType.Custom
local bStart = CF.new(v3(20, 4, 20))
cameraB.CFrame = bStart
want(Cinema.play({ seconds = 1, name = "Late", family = "Ember" }), "cinematic starts")
workspace.CurrentCamera = cameraB
INPUT.InputBegan:Fire({ UserInputType = Enum.UserInputType.Touch })
want(camera.CameraType == Enum.CameraType.Custom, "old camera restored at finish")
want(cameraB.CameraType == Enum.CameraType.Custom, "new live camera keeps its own type")
want(cameraB.CFrame == bStart, "new live camera keeps its CFrame")
want(not Cinema.playing(), "cinematic ended")
print("PASS8 R5 LATE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CINEMA.read_text(encoding="utf-8")

    def test_finish_binds_the_live_camera_before_restoring(self) -> None:
        play = self.raw[self.raw.index("function Cinema.play"):]
        finish = play[play.index("local function finish"):play.index("links[#links + 1] = RunService.RenderStepped")]
        self.assertIn("bindLiveCamera()", finish)
        self.assertLess(finish.index("bindLiveCamera()"), finish.index("if activeCamera then\n\t\t\t\tactiveCamera.CameraType = activeType"))

    def test_finish_still_restores_type_cframe_and_attributes(self) -> None:
        play = self.raw[self.raw.index("function Cinema.play"):]
        finish = play[play.index("local function finish"):play.index("links[#links + 1] = RunService.RenderStepped")]
        self.assertIn("activeCamera.CameraType = activeType", finish)
        self.assertIn("activeCamera.CFrame = activeCFrame", finish)
        self.assertIn('player:SetAttribute("HG_CinemaPlaying", false)', finish)
        self.assertIn('player:SetAttribute("HG_CinemaEnd", why)', finish)

    def run_cinema(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CINEMA_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cinema85.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_camera_swap_before_finish_restores_both_cameras(self) -> None:
        self.run_cinema(SPEC_LATE_SWAP, "PASS8 R5 LATE OK")


if __name__ == "__main__":
    unittest.main()
