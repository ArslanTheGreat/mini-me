"""Map audit pass 32 round 20: GateLinks.isOpen calls GetAttribute on bad player, gate or link (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round20(unittest.TestCase):
    def test_gate_links_is_open_guard(self) -> None:
        raw = (MAP / "GateLinks.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function isOpen('):raw.index('local function setPrompt(')]
        self.assertIn('if typeof(player) ~= "Instance" or typeof(gate) ~= "Instance" or type(link) ~= "table" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or typeof(gate) ~= "Instance" or type(link) ~= "table" then'), block.index('if testOpen and testOpen:IsA("BoolValue")'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('if testOpen and testOpen:IsA("BoolValue")'), block)


if __name__ == "__main__":
    unittest.main()
