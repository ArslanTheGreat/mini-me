"""Round 11 audit guards: world motion scans only once and all three loops tick slowly.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round11Audit(unittest.TestCase):
    def test_world_motion_does_not_rescan_on_movement(self) -> None:
        text = read(CLIENT / "WorldMotion.luau")
        self.assertNotIn("lastScanAt", text)
        self.assertNotIn("Magnitude > 50", text)
        self.assertEqual(2, text.count("fullScan()"),
                         "one definition and one startup call; no rescan in the heartbeat")
        heartbeat = text[text.index("RunService.Heartbeat:Connect"):]
        self.assertNotIn("fullScan()", heartbeat)
        self.assertIn("local TICK = 0.12", text)
        self.assertIn("if tickAcc < TICK then\n\t\treturn\n\tend", heartbeat)
        self.assertIn("slow += step", heartbeat)

    def test_creature_idle_has_no_timed_full_rescan(self) -> None:
        text = read(CLIENT / "CreatureIdle.luau")
        self.assertNotIn("task.wait(8)", text)
        self.assertNotIn("while true do\n\t\ttask.wait(8)", text)
        self.assertIn("workspace.DescendantAdded:Connect", text)
        self.assertIn("local function recollectSoon()", text)
        self.assertIn("acc -= TICK", text)
        self.assertIn("_G.HG_CREATURE_RECOLL = collect", text)
        self.assertEqual(1, text.count("workspace:GetDescendants()"),
                         "one collect scan; the lion lookup uses FindFirstChild")

    def test_world_motion_client_single_scan_and_incremental_parts(self) -> None:
        text = read(CLIENT / "WorldMotionClient.luau")
        self.assertEqual(1, text.count("workspace:GetDescendants()"),
                         "one startup scan covering parts and creatures together")
        cast_start = text.index("local function collectCast()")
        cast_end = text.index("local function tickCast")
        self.assertNotIn("workspace:GetDescendants()", text[cast_start:cast_end],
                         "collectCast no longer walks the whole workspace")
        self.assertEqual(1, text[cast_start:cast_end].count("m:GetDescendants()"),
                         "one pass per townsperson model finds both joints")
        self.assertIn("local function addPart(d)", text)
        self.assertIn("workspace.DescendantAdded:Connect(function(d)\n\tif d:IsA(\"BasePart\") then\n\t\taddPart(d)\n\tend\nend)",
                      text)
        self.assertLess(text.index("local creatures = {}"), text.index("local function collect()"),
                        "creatures table must exist before collect captures it")


if __name__ == "__main__":
    unittest.main()
