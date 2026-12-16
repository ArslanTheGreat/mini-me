"""Round 16 audit guards: SprintWind is event-driven and follows only while active.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
WIND = CLIENT / "SprintWind.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round16Audit(unittest.TestCase):
    def test_no_permanent_heartbeat_handler(self) -> None:
        text = read(WIND)
        self.assertNotIn("RunService.Heartbeat:Connect(function()", text,
                         "SprintWind must not keep a permanent per-frame poll")
        self.assertIn("followConn = RunService.Heartbeat:Connect(follow)", text)
        self.assertIn("local function stopFollow()", text)
        self.assertIn("followConn:Disconnect()", text)
        start = text[text.index("local function startBurst()"):text.index("local function stopBurst()")]
        self.assertIn("startFollow()", start)
        stop = text[text.index("local function stopBurst()"):text.index("local function evaluate()")]
        self.assertIn("stopFollow()", stop)

    def test_attribute_signals_drive_evaluate(self) -> None:
        text = read(WIND)
        self.assertIn("local function evaluate()", text)
        for sig in ("HG_SprintBurst", "HG_GaleUntil", "HG_GaleVisualUntil"):
            self.assertIn(f'player:GetAttributeChangedSignal("{sig}"):Connect(evaluate)', text)
        self.assertIn("player.CharacterAdded:Connect(evaluate)", text)
        self.assertIn("task.delay(math.max(0.05, galeUntil - now + 0.05), evaluate)", text)
        # the gale attribute reads stay in evaluate
        ev = text[text.index("local function evaluate()"):text.index("-- Pass 170: no permanent")]
        self.assertIn('player:GetAttribute("HG_GaleUntil")', ev)
        self.assertIn('player:GetAttribute("HG_GaleVisualUntil")', ev)

    def test_clear_host_disconnects_the_follow_loop(self) -> None:
        text = read(WIND)
        clear = text[text.index("local function clearHost()"):text.index("local function buildHost")]
        self.assertIn("followConn:Disconnect()", clear)
        self.assertIn("followConn = nil", clear)
        self.assertEqual(1, len(re.findall(r"RunService\.Heartbeat:Connect", text)))


if __name__ == "__main__":
    unittest.main()
