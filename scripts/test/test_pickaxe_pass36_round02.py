"""Pass 36 round 2: PickaxeJuiceClient banner reads refuse a non-Instance CurrentCamera"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round02Test(unittest.TestCase):
    def test_round_02_current_camera(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        width = code[code.index("local function bannerWidth(): number"):code.index("local banner = Instance.new(\"TextLabel\")")]
        bind = code[code.index("local function bindBannerCamera()"):code.index('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindBannerCamera)')]
        guard = 'if typeof(camera) ~= "Instance" then'
        self.assertIn(guard, width)
        self.assertIn("camera = nil", width[width.index(guard):])
        self.assertLess(width.index("local camera = workspace.CurrentCamera"), width.index(guard))
        self.assertLess(width.index(guard), width.index("local screen = camera and camera.ViewportSize.X or 0"))
        self.assertIn(guard, bind)
        self.assertIn("camera = nil", bind[bind.index(guard):])
        self.assertLess(bind.index(guard), bind.index("camera:GetPropertyChangedSignal"))


if __name__ == "__main__":
    unittest.main()
