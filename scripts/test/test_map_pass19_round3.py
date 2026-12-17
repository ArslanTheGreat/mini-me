"""Pass 19 round 3: NpcTalk trusts an existing HG_TalkPrompt child to be a ProximityPrompt."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "NpcTalk.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_wrong_class_prompt_is_replaced(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('local prompt = model:FindFirstChild("HG_TalkPrompt")', source)
            self.assertIn('if prompt and not prompt:IsA("ProximityPrompt") then', source)
            self.assertIn("prompt:Destroy()", source)
            self.assertIn("prompt = nil", source)
            self.assertLess(
                source.index('if prompt and not prompt:IsA("ProximityPrompt") then'),
                source.index("if not prompt then"),
            )

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
