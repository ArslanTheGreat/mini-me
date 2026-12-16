"""Pass 2 round 2: rare banner width falls back to 320 px and rebinds camera changes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round02Test(unittest.TestCase):
    def test_banner_width_fallback_and_camera_rebind(self) -> None:
        code = strip_comments(JUICE.read_text(encoding="utf-8"))
        width = code[code.index("local function bannerWidth(): number"):code.index("local banner = Instance.new")]
        self.assertIn("return math.min(520, math.max(220, screen - 24))", width)
        self.assertIn("or 0", width)
        self.assertNotIn("or 1280", width)
        self.assertIn("local function bindBannerCamera()", code)
        self.assertIn("bannerCamera = camera", code)
        self.assertIn("bannerCameraConn:Disconnect()", code)
        self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindBannerCamera)', code)


if __name__ == "__main__":
    unittest.main()
