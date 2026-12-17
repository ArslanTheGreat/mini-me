"""Pass 17 round 12: RusticFinish hides old domes and sweep balls without clearing collision/query/touch."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticFinish.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.domes = self.beta[self.beta.index("function Finish.domes()"):self.beta.index("-- ---------------------------------------------------------------- the small balls")]
        self.sweep = self.beta[self.beta.index("function Finish.sweep()"):self.beta.index("-- ---------------------------------------------------------------- the climb joins")]

    def test_domes_hide_clears_flags(self) -> None:
        for flag in ("d.CanCollide = false", "d.CanQuery = false", "d.CanTouch = false"):
            self.assertIn(flag, self.domes)
            self.assertLess(self.domes.index(flag), self.domes.index("hidden += 1"))

    def test_sweep_hide_clears_flags(self) -> None:
        for flag in ("d.CanCollide = false", "d.CanQuery = false", "d.CanTouch = false"):
            self.assertIn(flag, self.sweep)
            self.assertLess(self.sweep.index(flag), self.sweep.index("hidden += 1"))

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
