"""Pass 7 round 18: UltimateCinema follows a camera swap and restores the live camera."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CINEMA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"

SPEC_SWAP = r"""
local cameraB = newInstance("Part", "CameraB")
cameraB.CameraType = Enum.CameraType.Custom
local bStart = CF.new(v3(20, 4, 20))
cameraB.CFrame = bStart
want(Cinema.play({ seconds = 1, name = "Swap", family = "Ember" }), "cinematic starts")
want(camera.CameraType == Enum.CameraType.Scriptable, "old camera is Scriptable at start")
workspace.CurrentCamera = cameraB
RUN.RenderStepped:Fire(0.016)
want(camera.CameraType == Enum.CameraType.Custom, "old camera is restored after the swap, got " .. tostring(camera.CameraType))
want(cameraB.CameraType == Enum.CameraType.Scriptable, "new live camera is made Scriptable, got " .. tostring(cameraB.CameraType))
want(cameraB.CFrame.LookAt ~= nil, "new live camera is written with the cinematic lookAt")
INPUT.InputBegan:Fire({ UserInputType = Enum.UserInputType.Touch })
want(camera.CameraType == Enum.CameraType.Custom, "old camera stays restored at finish")
want(cameraB.CameraType == Enum.CameraType.Custom, "new camera gets its own camera type back, got " .. tostring(cameraB.CameraType))
want(cameraB.CFrame == bStart, "new camera gets its own CFrame back")
want(not Cinema.playing(), "cinematic ended")
print("PASS7 R18 SWAP OK")
"""

SPEC_ROUNDTRIP = r"""
local cameraB = newInstance("Part", "CameraB")
cameraB.CameraType = Enum.CameraType.Custom
local bStart = CF.new(v3(20, 4, 20))
cameraB.CFrame = bStart
local aStart = camera.CFrame
want(Cinema.play({ seconds = 1, name = "Swap", family = "Ember" }), "cinematic starts")
workspace.CurrentCamera = cameraB
RUN.RenderStepped:Fire(0.016)
want(camera.CameraType == Enum.CameraType.Custom, "old camera restored after swap to B")
want(cameraB.CameraType == Enum.CameraType.Scriptable, "B is Scriptable")
workspace.CurrentCamera = camera
RUN.RenderStepped:Fire(0.016)
want(cameraB.CameraType == Enum.CameraType.Custom, "B restored when the camera swaps back")
want(cameraB.CFrame == bStart, "B gets its CFrame back")
want(camera.CameraType == Enum.CameraType.Scriptable, "original camera becomes live and Scriptable again")
RUN.RenderStepped:Fire(0.016)
want(camera.CameraType == Enum.CameraType.Scriptable, "original camera stays Scriptable during play")
INPUT.InputBegan:Fire({ UserInputType = Enum.UserInputType.Touch })
want(camera.CameraType == Enum.CameraType.Custom, "original camera restored at finish")
want(camera.CFrame == aStart, "original camera gets its own CFrame back")
want(cameraB.CameraType == Enum.CameraType.Custom, "B stays restored at finish")
print("PASS7 R18 ROUNDTRIP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.src = CINEMA.read_text(encoding="utf-8")

    def test_play_follows_the_live_camera_and_restores_it(self) -> None:
        play = self.src[self.src.index("function Cinema.play"):]
        self.assertIn("local activeCamera = camera", play)
        self.assertIn("local activeType = camera.CameraType", play)
        self.assertIn("local activeCFrame = camera.CFrame", play)
        self.assertIn("local function bindLiveCamera()", play)
        self.assertIn("local live = workspace.CurrentCamera", play)
        self.assertIn("activeCamera = live", play)
        self.assertIn("activeType = live.CameraType", play)
        self.assertIn("activeCFrame = live.CFrame", play)
        self.assertIn("live.CameraType = Enum.CameraType.Scriptable", play)
        self.assertIn("bindLiveCamera()", play)
        finish = play[play.index("local function finish"):play.index("links[#links + 1] = RunService.RenderStepped")]
        self.assertIn("activeCamera.CameraType = activeType", finish)
        self.assertIn("activeCamera.CFrame = activeCFrame", finish)
        self.assertLess(play.index("bindLiveCamera()"), play.index("activeCamera.CFrame = CFrame.lookAt(at, focus)"))

    def run_cinema(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CINEMA_SOURCE__", self.src) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cinema718.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_camera_swap_during_cinematic_restores_both_cameras(self) -> None:
        self.run_cinema(SPEC_SWAP, "PASS7 R18 SWAP OK")

    def test_camera_swap_back_moves_the_zoom_and_restores_both(self) -> None:
        self.run_cinema(SPEC_ROUNDTRIP, "PASS7 R18 ROUNDTRIP OK")


if __name__ == "__main__":
    unittest.main()
