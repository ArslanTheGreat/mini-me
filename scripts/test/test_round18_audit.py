"""Round 18 audit guards: UndergroundLight cancels old fades and keeps a good area list.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
LIGHT = CLIENT / "UndergroundLight.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round18Audit(unittest.TestCase):
    def test_area_boxes_are_cached_and_invalidated_by_attributes(self) -> None:
        text = read(LIGHT)
        fresh = text[text.index("local function freshAreas()"):text.index("local function positionOf()")]
        self.assertIn("if areas then\n\t\treturn areas\n\tend", fresh)
        self.assertIn("if areasAt > 0 and now - areasAt < 10 then\n\t\treturn nil\n\tend", fresh)
        self.assertNotIn("if areas and now - areasAt < 10 then", fresh)
        self.assertIn('workspace:GetAttributeChangedSignal(string.format("HG_%s_Min", name)):Connect(invalidateAreas)', text)
        self.assertIn('workspace:GetAttributeChangedSignal(string.format("HG_%s_Max", name)):Connect(invalidateAreas)', text)

    def test_new_fade_cancels_the_old_tweens(self) -> None:
        text = read(LIGHT)
        self.assertIn("local function cancelTween(field: string)", text)
        self.assertIn('cancelTween("light")', text)
        self.assertIn('cancelTween("atmos")', text)
        self.assertIn('cancelTween("grade")', text)
        fade = text[text.index("local function fadeTo(target, preset)"):text.index("local function enter(name)")]
        self.assertLess(fade.index('cancelTween("light")'), fade.index("TweenService:Create(Lighting"))
        self.assertIn("if fade.light == tween then", fade)
        self.assertIn("completed:Disconnect()", fade)
        self.assertEqual(1, fade.count("local tween = TweenService:Create(Lighting"))
        self.assertIn("fade.light = tween", fade)
        self.assertIn("fade.atmos = atmosTween", fade)
        self.assertIn("fade.grade = gradeTween", fade)

    def test_completed_only_clears_fading_for_the_current_tween(self) -> None:
        text = read(LIGHT)
        comp = text[text.index("completed = tween.Completed:Connect"):text.index("\ttween:Play()")]
        self.assertIn("if fade.light == tween then", comp)
        self.assertIn("fading = false", comp)


if __name__ == "__main__":
    unittest.main()
