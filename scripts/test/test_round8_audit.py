"""Round 8 audit guards: PickaxeJuiceClient pools its hit sound, stays quiet, and finds cores by tag.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CLIENT = SRC / "client"
SERVER = SRC / "server"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round8Audit(unittest.TestCase):
    def test_hit_sound_is_a_pool_not_one_instance_per_hit(self) -> None:
        text = read(CLIENT / "PickaxeJuiceClient.luau")
        self.assertEqual(1, text.count('Instance.new("Sound")'),
                         "the pooled sounds are made once in ensureHitSounds")
        self.assertIn("local function ensureHitSounds(root)", text)
        self.assertIn("sound.TimePosition = 0", text)
        self.assertIn("sound:Play()", text)
        hit = text[text.index("local function hitSound()"):]
        self.assertNotIn("sound:Destroy()", hit, "a hit must not destroy a pooled sound")
        self.assertIn("sound:Destroy()", text, "release and stale-pool cleanup destroy the old pooled sound")
        self.assertNotIn("task.delay(1.2", text)

    def test_impact_debug_prints_are_off_by_default(self) -> None:
        text = read(CLIENT / "PickaxeJuiceClient.luau")
        self.assertIn("local DEBUG = false", text)
        self.assertIn('if DEBUG then\n\t\tprint(string.format("[Juice] event type', text)
        self.assertIn('if DEBUG then\n\t\tlocal handle = state.tool', text)
        self.assertNotIn('\n\tprint(string.format("[Juice] hit %s', text)

    def test_cores_are_found_by_collection_tag_not_workspace_scan(self) -> None:
        client = read(CLIENT / "PickaxeJuiceClient.luau")
        server = read(SERVER / "PhysicalMining.luau")
        self.assertNotIn("workspace:GetDescendants()", client)
        self.assertIn('CollectionService:GetTagged("GemCore")', client)
        self.assertIn('CollectionService:GetInstanceAddedSignal("GemCore")', client)
        self.assertIn('CollectionService:GetInstanceRemovedSignal("GemCore")', client)
        self.assertIn('CollectionService:AddTag(core, "GemCore")', server)
        self.assertIn('local CollectionService = game:GetService("CollectionService")', server)


if __name__ == "__main__":
    unittest.main()
