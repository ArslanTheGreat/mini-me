"""Pass 48 round 15: PickaxeJuiceClient.bannerWidth refuses a non-Camera CurrentCamera."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bannerWidth(): number"):code.index("local banner = Instance.new(\"TextLabel\")")]
        guard = 'if typeof(camera) == "Instance" and not camera:IsA("Camera") then'
        read = "local screen = camera and camera.ViewportSize.X or 0"
        self.assertIn(guard, fn)
        self.assertIn("camera = nil", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
