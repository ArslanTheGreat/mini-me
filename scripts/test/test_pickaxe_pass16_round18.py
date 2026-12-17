"""Pass 16 round 18: MineLifeClient contact blow wraps FireServer in pcall."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round18Test(unittest.TestCase):
    def test_contact_fire_server_pcall(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        send = cb[cb.index("if ev then"):cb.index("else", cb.index("if ev then"))]
        self.assertIn("pcall(function()", send)
        self.assertIn("ev:FireServer(aim)", send)
        self.assertIn("local okSend, errSend = pcall(function()", send)
        self.assertIn("if not okSend then", send)
        self.assertIn("[Swing] Swing remote failed:", send)
        self.assertLess(cb.index("sent = true"), cb.index("local okSend, errSend = pcall(function()"))


if __name__ == "__main__":
    unittest.main()
