"""Pass 9 round 3: NpcTalk dresses person models added after the first start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function NpcTalk.start()"):]

    def test_start_uses_one_dress_helper_for_scan_and_new_models(self) -> None:
        self.assertIn("local function dressModel(model)", self.start)
        self.assertIn("for _, model in ipairs(workspace:GetDescendants()) do", self.start)
        self.assertIn("dressModel(model)", self.start)
        self.assertIn("workspace.DescendantAdded:Connect(function(part)", self.start)
        self.assertLess(self.start.index("local function dressModel(model)"), self.start.index("workspace:GetDescendants()"))
        self.assertLess(self.start.index("workspace:GetDescendants()"), self.start.index("workspace.DescendantAdded:Connect"))

    def test_dress_helper_is_idempotent_and_reuses_prompt_and_line(self) -> None:
        body = self.start[self.start.index("local function dressModel(model)"):self.start.index("for _, model in ipairs(workspace:GetDescendants()) do")]
        self.assertIn('if not isPerson(model) or wired[model] then', body)
        self.assertIn("wired[model] = true", body)
        self.assertIn("local prompt = model:FindFirstChild(\"HG_TalkPrompt\")", body)
        self.assertIn("prompt.Triggered:Connect(function(player)", body)
        self.assertIn('model:SetAttribute("HG_TalkDressed", true)', body)
        self.assertIn("dressed += 1", body)
        self.assertLess(body.index("wired[model] = true"), body.index('model:SetAttribute("HG_TalkDressed", true)'))

    def test_new_model_watcher_updates_counts_and_attributes(self) -> None:
        watcher = self.start[self.start.index("workspace.DescendantAdded:Connect(function(part)"):]
        self.assertIn("dressModel(model)", watcher)
        self.assertIn('workspace:SetAttribute("HG_TalkPrompts", prompts)', watcher)
        self.assertIn('workspace:SetAttribute("HG_TalkClosed", closed)', watcher)
        self.assertIn("NpcTalk.dressed = dressed", watcher)
        self.assertIn("if model and dressModel(model) then", watcher)


if __name__ == "__main__":
    unittest.main()
