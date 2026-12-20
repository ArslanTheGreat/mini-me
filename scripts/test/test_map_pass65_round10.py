"""Map audit pass 65 round 10 (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
CLIENT = ROOT / "projects/hidden-gems/Client/TravelDoorsClient.luau"
BCLIENT = ROOT / "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"
PROOF = ROOT / "captures/map-audit-pass65/real-proof.log"
WAITPROOF = ROOT / "captures/map-audit-pass65/wait-line-proof.log"
ARRPROOF = ROOT / "captures/map-audit-pass65/arrival-hold-proof.log"
FAILPROOF = ROOT / "captures/map-audit-pass65/failed-line-proof.log"
DOC = ROOT / "docs/MAP-AUDIT-PASS65.md"


def src(p=MAP):
    return p.read_text(encoding="utf-8")


def proof(p=PROOF):
    return p.read_text(encoding="utf-8")


class MapPass65Round10(unittest.TestCase):
    def test_fix(self):
        c = src(CLIENT)
        show = c[c.index("local function showLine(text: string)"):c.index("TeleportService.TeleportInitFailed:Connect")]
        self.assertIn("local old = playerGui:FindFirstChild(\"HG_TravelLine\")", show)
        self.assertIn("if currentLine and currentLine.Text == shown then", show)
        self.assertIn("return", show)
        self.assertIn("local function clearLine()", c)
        self.assertIn("FAILED_LINE_NO_REPEAT_ON_PRESS=1", proof(FAILPROOF))


if __name__ == "__main__":
    unittest.main()
