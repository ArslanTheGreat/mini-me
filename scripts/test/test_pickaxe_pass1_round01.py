"""Pass 1 round 1: R6 swing uses joint C0 only, never Right Shoulder.Transform."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round01Test(unittest.TestCase):
    def test_swing_never_writes_transform_only_c0(self) -> None:
        raw = SWING.read_text(encoding="utf-8")
        code = code_only(raw)
        self.assertEqual([], re.findall(r"([\w.]+)\.Transform\s*=", code),
                         "R6 swing must use joint C0 only; no .Transform writes are allowed")
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", code)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", code)


if __name__ == "__main__":
    unittest.main()
