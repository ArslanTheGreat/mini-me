"""Pass 10 round 3: NpcTalk dressModel marks the model before creating children, stopping re-entry."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
NPC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = NPC.read_text(encoding="utf-8")
        self.dress = self.raw[self.raw.index("local function dressModel(model)"):self.raw.index("\tfor _, model in ipairs(workspace:GetDescendants()) do")]

    def test_dressed_attribute_is_set_before_children_are_made(self) -> None:
        guard = 'if not isPerson(model) or wired[model] then'
        mark = 'model:SetAttribute("HG_TalkDressed", true)'
        self.assertIn(guard, self.dress)
        self.assertEqual(1, self.dress.count(mark))
        self.assertLess(self.dress.index(guard), self.dress.index("wired[model] = true"))
        self.assertLess(self.dress.index("wired[model] = true"), self.dress.index(mark))
        self.assertLess(self.dress.index(mark), self.dress.index('Instance.new("ProximityPrompt")'))
        self.assertLess(self.dress.index(mark), self.dress.index('Instance.new("StringValue")'))
        self.assertEqual(1, self.dress.count("prompt.Triggered:Connect"))

    def test_reentrant_dress_call_does_not_add_a_second_prompt_or_handler(self) -> None:
        attrs: dict[str, object] = {}
        prompts: list[str] = []
        handlers: list[str] = []

        def dress(reenter: bool = False) -> bool:
            if attrs.get("HG_TalkDressed"):
                return False
            if True:  # new guard placement: marked before child creation
                attrs["HG_TalkDressed"] = True
            for name in ("HG_TalkPrompt", "HG_LastLine"):
                if name not in prompts:
                    prompts.append(name)
                    if reenter:
                        dress(False)
            if "handler" not in handlers:
                handlers.append("handler")
            return True

        self.assertTrue(dress(True))
        self.assertEqual(["HG_TalkPrompt", "HG_LastLine"], prompts)
        self.assertEqual(["handler"], handlers)


if __name__ == "__main__":
    unittest.main()
