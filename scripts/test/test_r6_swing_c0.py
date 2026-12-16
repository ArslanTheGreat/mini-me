"""R6 pickaxe swing uses Right Shoulder.C0, not Transform (PC Play fix)."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class R6SwingC0Test(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SWING.read_text(encoding="utf-8")
        self.code = code_only(self.raw)

    def test_render_step_writes_rest_c0_base_rotation_in_torso_frame(self) -> None:
        self.assertIn("PickaxeSwing.R6_WRITER = \"shoulder C0 in BindToRenderStep after Animator\"", self.raw)
        self.assertIn("shoulderBaseC0 = if shoulder:IsA(\"Motor6D\") then shoulder.C0 else nil", self.code)
        self.assertIn("local pivot = current.shoulderBaseC0.Position", self.code)
        self.assertIn(
            "live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0",
            self.code,
        )
        self.assertLess(self.code.index("local pivot = current.shoulderBaseC0.Position"),
                        self.code.index("live.C0 = CFrame.new(pivot) * current.visiblePose"),
                        "the rest C0 pivot is read before the C0 write")

    def test_transform_is_never_written(self) -> None:
        transforms = re.findall(r"([\w.]+)\.Transform\s*=", self.code)
        self.assertEqual([], transforms, "the R6 swing uses joint C0 only, never .Transform")
        self.assertNotIn("shoulderBase * current.visiblePose", self.code)
        self.assertNotIn("shoulder.Shoulder", self.code)

    def test_release_restores_rest_c0(self) -> None:
        release = self.code[self.code.index("function PickaxeSwing.release(character)"):
                            self.code.index("function PickaxeSwing.attach(tool, character)")]
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", release)
        self.assertNotIn(".Transform", release)
        self.assertIn("state.visiblePose = nil", release)


if __name__ == "__main__":
    unittest.main()
