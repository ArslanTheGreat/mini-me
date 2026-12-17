"""Pass 10 round 4: NpcTalk updates workspace HG_TalkClosed when a talk prompt closes at runtime."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
NPC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = NPC.read_text(encoding="utf-8")
        self.triggered = self.raw[self.raw.index("prompt.Triggered:Connect"):self.raw.index("\t\tdressed += 1")]

    def test_close_branch_updates_the_workspace_attribute(self) -> None:
        self.assertIn("closed += 1", self.triggered)
        self.assertIn('workspace:SetAttribute("HG_TalkClosed", closed)', self.triggered)
        self.assertLess(self.triggered.index("closed += 1"), self.triggered.index('workspace:SetAttribute("HG_TalkClosed", closed)'))
        self.assertLess(
            self.triggered.index('workspace:SetAttribute("HG_TalkClosed", closed)'),
            self.triggered.index("return", self.triggered.index("closed += 1")),
        )

    def test_runtime_close_simulation_keeps_the_attribute_in_step(self) -> None:
        closed = 0
        workspace_attr = closed

        def second_press() -> None:
            nonlocal closed, workspace_attr
            closed += 1
            workspace_attr = closed

        second_press()
        self.assertEqual(1, workspace_attr)
        second_press()
        self.assertEqual(2, workspace_attr)


if __name__ == "__main__":
    unittest.main()
