"""Pass 17 round 16: TalkBox.stopWalk ignores a NaN WalkSpeed and never restores a safe speed."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.stop = self.beta[self.beta.index("local function stopWalk()"):self.beta.index("local function giveWalkBack()")]

    def test_stop_walk_guards_nonfinite(self) -> None:
        self.assertIn("local FALLBACK_WALK = 16", self.beta)
        self.assertIn("local function finiteWalk(value)", self.beta)
        self.assertIn("local speed = finiteWalk(hum.WalkSpeed)", self.stop)
        self.assertIn("elseif not speed then", self.stop)
        self.assertIn("savedWalk = FALLBACK_WALK", self.stop)
        self.assertIn("hum.WalkSpeed = 0", self.stop)

    def test_give_walk_back_restores_saved(self) -> None:
        self.assertIn("if savedWalk and savedHumanoid and savedHumanoid == hum and hum.Parent then", self.beta)
        self.assertIn("hum.WalkSpeed = savedWalk", self.beta)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
