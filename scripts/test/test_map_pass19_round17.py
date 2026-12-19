"""Pass 19 round 17: FallSave treats an infinite or future HG_DeepGateAt as a fresh gate for every frame."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_by_gate_requires_finite_past_timestamp(self) -> None:
        phrase = "local byGate = type(gateAt) == \"number\" and gateAt == gateAt and gateAt ~= math.huge and gateAt ~= -math.huge and gateAt <= now and (now - gateAt) < 2"
        for source in (self.beta, self.map):
            self.assertIn(phrase, source)
            self.assertNotIn("local byGate = type(gateAt) == \"number\" and (now - gateAt) < 2", source)
            self.assertLess(source.index('local gateAt = player:GetAttribute("HG_DeepGateAt")'), source.index(phrase))
            self.assertLess(source.index(phrase), source.index("if byGate or byJump"))

    def test_has_ground_floor_band_still_present(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("cf.Position.Y - 3", source)
            self.assertIn("Vector3.new(2.5, 4, 2.5)", source)


if __name__ == "__main__":
    unittest.main()
