"""Pass 20 round 7: FallSave.byGate treats +infinite HG_DeepGateAt as a fresh gate and forgets ground every frame."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_gate_time_must_be_finite(self) -> None:
        wanted = 'local byGate = type(gateAt) == "number" and gateAt == gateAt and gateAt ~= math.huge and gateAt ~= -math.huge and (now - gateAt) < 2'
        for source in (self.beta, self.map):
            self.assertIn(wanted, source)
            self.assertNotIn('local byGate = type(gateAt) == "number" and (now - gateAt) < 2', source)

    def test_map_keeps_its_extra_spots(self) -> None:
        self.assertIn("Lost Meridian tide vault", self.map)
        self.assertIn("Hollow lantern vault", self.beta)


if __name__ == "__main__":
    unittest.main()
