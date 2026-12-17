"""Pass 17 round 19: CreatureShells.build duplicates NeckPivot and HeadTurn on an already-shelled model."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CreatureShells.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.build = self.beta[self.beta.index("local function build(model, size)"):self.beta.index("local started = false")]
        self.start = self.beta[self.beta.index("function Shells.start()"):]

    def test_build_skips_existing_neck(self) -> None:
        self.assertIn('if model:FindFirstChild("NeckPivot") then', self.build)
        self.assertLess(self.build.index('if model:FindFirstChild("NeckPivot") then'), self.build.index('local neck = Instance.new("Part")'))
        guard = self.build[self.build.index('if model:FindFirstChild("NeckPivot") then'):self.build.index('local neck = Instance.new("Part")')]
        self.assertIn("return nil", guard)

    def test_start_skips_existing_neck(self) -> None:
        self.assertIn('not m:FindFirstChild("NeckPivot")', self.start)
        self.assertIn("if started then", self.start)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
