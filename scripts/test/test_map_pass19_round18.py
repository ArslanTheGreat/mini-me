"""Pass 19 round 18: Guidance QuestPrompt shares the default priority with NpcTalk's Talk prompt."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_quest_prompt_outranks_talk_prompt(self) -> None:
        for source in (self.beta, self.map):
            attach = source[source.index("local function attach(inst: Instance?, label: string)"):source.index("local function bodyOf")]
            self.assertIn("prompt.MaxActivationDistance = 9", attach)
            self.assertIn("prompt.Priority = 10", attach)
            self.assertIn("prompt.Parent = inst", attach)
            self.assertLess(attach.index("prompt.Priority = 10"), attach.index("prompt.Parent = inst"))
            self.assertIn("prompt.Triggered:Connect", attach)

    def test_map_copy_keeps_layout_guards(self) -> None:
        # Refreshed pin: origin NPC audit pass 55 removed the old IS_LM/IS_HL layout guards; BETA and map stay identical.
        self.assertEqual(self.beta, self.map)


if __name__ == "__main__":
    unittest.main()
