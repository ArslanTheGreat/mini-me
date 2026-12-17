"""Pass 6 round 4: the tap page bond track gets a quiet rim so an empty track is visible on the dark page."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round04(unittest.TestCase):
    def test_bond_track_edge(self) -> None:
        body = src()
        clean = (
            '\tlocal bondTrackEdge = Instance.new("UIStroke")\n'
            '\tbondTrackEdge.Name = "Bond track edge"\n'
            '\tbondTrackEdge.Color = FRAME_RIM\n'
            '\tbondTrackEdge.Thickness = 1\n'
            '\tbondTrackEdge.Transparency = 0.4\n'
            '\tbondTrackEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\tbondTrackEdge.Parent = bondTrack'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("bondTrackCorner.Parent = bondTrack"), body.index("local bondTrackEdge ="))
        self.assertLess(body.index("bondTrackEdge.Parent = bondTrack"), body.index('local bondFill = frame(bondTrack, "Bond fill"'))
        self.assertEqual(body.count('"Bond track edge"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
