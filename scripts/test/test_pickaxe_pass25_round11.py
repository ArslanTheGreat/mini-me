"""Pass 25 round 11: MineLifeClient.cameraReport requires a BasePart root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function cameraReport()'):code.index('local function pressSwing(source: string)')]
        lines = [
        'local root = ch and ch:FindFirstChild("HumanoidRootPart")',
        'if root and not root:IsA("BasePart") then',
        'root = nil',
        'local subject = cam and cam.CameraSubject',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
