"""Pass 40 round 2: MineLifeClient.screenWidth refuses a non-Instance CurrentCamera.

New in pass 40: pass 36 round 2 guarded the PickaxeJuiceClient banner camera; MineLifeClient.screenWidth still read ViewportSize on a non-Instance CurrentCamera.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function screenWidth(): number'):code.index('local pickupHint = Instance.new')]
        self.assertIn('local camera = workspace.CurrentCamera', fn)
        self.assertIn('if camera ~= nil and typeof(camera) ~= "Instance" then', fn)
        self.assertIn('camera = nil', fn)
        self.assertIn('local width = camera and camera.ViewportSize.X or 0', fn)
        self.assertLess(fn.index('local camera = workspace.CurrentCamera'), fn.index('if camera ~= nil and typeof(camera) ~= "Instance" then'))
        self.assertLess(fn.index('if camera ~= nil and typeof(camera) ~= "Instance" then'), fn.index('camera = nil'))
        self.assertLess(fn.index('camera = nil'), fn.index('local width = camera and camera.ViewportSize.X or 0'))


if __name__ == "__main__":
    unittest.main()
