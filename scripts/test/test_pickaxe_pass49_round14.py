"""Pass 49 round 14: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindBannerCamera()"):code.index('workspace:GetPropertyChangedSignal("CurrentCamera")', code.index("local function bindBannerCamera()"))]
        guard = 'if typeof(camera) == "Instance" and not camera:IsA("Camera") then'
        read = 'if camera == bannerCamera then'
        self.assertIn(guard, fn)
        self.assertIn('if typeof(camera) ~= "Instance" then', fn)
        self.assertLess(fn.index('if typeof(camera) ~= "Instance" then'), fn.index(guard))
        self.assertIn('camera = nil', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
