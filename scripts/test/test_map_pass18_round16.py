"""Pass 18 round 16: map OreRevamp delays and refill arithmetic trust raw RespawnSeconds."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "OreRevamp.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass18Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.map = text(MAP)

    def test_helper_has_finite_positive_fallback(self) -> None:
        self.assertIn("local function respawnSeconds(m)", self.map)
        block = self.map[self.map.index("local function respawnSeconds(m)"):self.map.index("local function near(player, t)")]
        self.assertIn('numberAttr(m and m:GetAttribute("RespawnSeconds")) or 60', block)
        self.assertIn("n ~= n", block)
        self.assertIn("n == math.huge", block)
        self.assertIn("n == -math.huge", block)
        self.assertIn("n <= 0", block)
        self.assertIn("return 60", block)

    def test_all_timer_and_refill_sites_use_helper(self) -> None:
        self.assertIn('task.delay(respawnSeconds(s.m), function()', self.map)
        self.assertIn('task.delay(respawnSeconds(m),respawn,s)', self.map)
        self.assertIn('copy.refill=workspace:GetServerTimeNow()+respawnSeconds(s.m)*Growth.refill(p)', self.map)
        self.assertNotIn('task.delay(s.m:GetAttribute("RespawnSeconds")', self.map)
        self.assertNotIn('task.delay(m:GetAttribute("RespawnSeconds")', self.map)
        self.assertNotIn('GetServerTimeNow()+s.m:GetAttribute("RespawnSeconds")', self.map)


if __name__ == "__main__":
    unittest.main()
