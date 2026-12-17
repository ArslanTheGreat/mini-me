"""Pass 17 round 13: RusticFinish climb decorations collide and can snag feet on the route."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticFinish.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.climb = self.beta[self.beta.index("function Finish.climb()"):self.beta.index("local started = false")]

    def test_climb_decorative_parts_non_colliding(self) -> None:
        self.assertNotIn("M.Wood, true", self.climb)
        for needle in (
            "Vector3.new(0.9, 0.22, 0.22), P.timberDark, M.Wood, false)",
            "Vector3.new(0.22, 0.22, 0.9), P.timberDark, M.Wood, false)",
            "Vector3.new(d.Size.X * 0.55, 0.18, 0.7), P.timberDark, M.Wood, false)",
            "Vector3.new(w * 0.56, 0.26, dp), P.timberDark, M.Wood, false)",
            "Vector3.new(0.28, 6.2, 0.28), P.timber, M.Wood, false)",
        ):
            self.assertIn(needle, self.climb)

    def test_route_parts_still_join(self) -> None:
        for name in ("Route support", "Route deck", "Bridge plank", "Rail post"):
            self.assertIn(name, self.climb)
        self.assertIn("Post brace", self.climb)
        self.assertIn("Stone foot", self.climb)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
