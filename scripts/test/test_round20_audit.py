"""Round 20 audit guards: QualityClient no polling loop, one workspace scan, 44 px row, repaint on change.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
QUALITY = CLIENT / "QualityClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round20Audit(unittest.TestCase):
    def test_no_permanent_polling_loop(self) -> None:
        text = read(QUALITY)
        self.assertNotIn("while true do", text)
        self.assertNotIn("task.wait(0.5)", text)
        self.assertIn("if ROW and ROW.root and ROW.root.Visible then\n\t\tpaintRow()\n\tend", text)

    def test_one_workspace_walk_in_setLow(self) -> None:
        text = read(QUALITY)
        self.assertNotIn("local function allLights()", text)
        self.assertEqual(1, text.count("workspace:GetDescendants()"))
        setlow = text[text.index("local function setLow(on)"):text.index("UserInputService.InputBegan")]
        self.assertEqual(1, setlow.count("workspace:GetDescendants()"))
        self.assertIn('d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("SurfaceLight")', setlow)
        self.assertIn("elseif d:IsA(\"BasePart\") then\n\t\t\t\tlowPart(d)", setlow)

    def test_quality_row_is_44_px_and_fits_narrow_panel(self) -> None:
        text = read(QUALITY)
        self.assertIn("value.Size = UDim2.fromOffset(120, 44)", text)
        self.assertIn("label.Size = UDim2.new(1, -176, 0, 44)", text)
        self.assertIsNone(re.search(r"fromOffset\(120, 40\)", text))
        self.assertNotIn("fromOffset(320, 132)", text)


if __name__ == "__main__":
    unittest.main()
