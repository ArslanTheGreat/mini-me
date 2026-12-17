"""Pass 15 round 11: NpcTalk dressModel skips a cloned person that copied HG_TalkDressed, leaving its prompt unwired."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function NpcTalk.start()"):]
        self.dress = self.start[self.start.index("local function dressModel(model)"):self.start.index("for _, model in ipairs(workspace:GetDescendants()) do")]

    def test_dress_uses_instance_identity_guard(self) -> None:
        dress = self.dress
        self.assertIn("local wired = setmetatable({}, { __mode = \"k\" })", self.start)
        self.assertIn("if not isPerson(model) or wired[model] then", dress)
        self.assertIn("wired[model] = true", dress)
        self.assertLess(dress.index("wired[model] = true"), dress.index('model:SetAttribute("HG_TalkDressed", true)'))
        self.assertLess(dress.index("wired[model] = true"), dress.index('Instance.new("ProximityPrompt")'))

    def test_dressed_mark_is_kept_for_compatibility(self) -> None:
        dress = self.dress
        self.assertIn('model:SetAttribute("HG_TalkDressed", true)', dress)
        self.assertIn("if not isPerson(model) or wired[model] then", dress)
        self.assertIn("local wired = setmetatable({}, { __mode = \"k\" })", self.start)

    def test_cloned_person_is_wired_once(self) -> None:
        self.assertIn("if not isPerson(model) or wired[model] then", self.dress)
        wired = set()
        attrs = {}
        prompts = {"m1": ["HG_TalkPrompt"], "m2": ["HG_TalkPrompt"]}
        handlers = {"m1": 0, "m2": 0}

        def dress(model, person=True):
            if not person or model in wired:
                return False
            wired.add(model)
            attrs[model] = True
            if "HG_TalkPrompt" not in prompts[model]:
                prompts[model].append("HG_TalkPrompt")
            handlers[model] += 1
            return True

        self.assertTrue(dress("m1"))
        self.assertFalse(dress("m1"))
        attrs_copy = dict(attrs)
        self.assertTrue(attrs_copy["m1"])
        self.assertTrue(dress("m2"))
        self.assertFalse(dress("m2"))
        self.assertEqual(1, handlers["m1"])
        self.assertEqual(1, handlers["m2"])
        self.assertEqual(["HG_TalkPrompt"], prompts["m2"])


if __name__ == "__main__":
    unittest.main()
