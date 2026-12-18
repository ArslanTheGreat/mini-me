"""Pass 40 round 3: MineLifeClient.cameraReport refuses a non-Instance CurrentCamera.

New in pass 40: pass 36 round 2 guarded the PickaxeJuiceClient banner camera and pass 40 round 1 the hint camera; cameraReport still read CameraSubject and CFrame on a non-Instance CurrentCamera.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function cameraReport()'):code.index('local function pressSwing')]
        self.assertIn('local cam = workspace.CurrentCamera', fn)
        self.assertIn('if cam ~= nil and typeof(cam) ~= "Instance" then', fn)
        self.assertIn('cam = nil', fn)
        self.assertIn('local subject = cam and cam.CameraSubject', fn)
        self.assertLess(fn.index('local cam = workspace.CurrentCamera'), fn.index('if cam ~= nil and typeof(cam) ~= "Instance" then'))
        self.assertLess(fn.index('if cam ~= nil and typeof(cam) ~= "Instance" then'), fn.index('cam = nil'))
        self.assertLess(fn.index('cam = nil'), fn.index('local subject = cam and cam.CameraSubject'))


if __name__ == "__main__":
    unittest.main()
